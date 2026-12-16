// Exact input arithmetic; floats are confined to the explicitly labeled softmax control.
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
export class Rational{
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(d===0n)throw Error('Denominator must not be zero.');if(d<0n){n=-n;d=-d}const g=gcd(n,d);this.n=n/g;this.d=d/g}
 add(v){return new Rational(this.n*v.d+v.n*this.d,this.d*v.d)}
 sub(v){return new Rational(this.n*v.d-v.n*this.d,this.d*v.d)}
 mul(v){return new Rational(this.n*v.n,this.d*v.d)}
 div(v){return new Rational(this.n*v.d,this.d*v.n)}
 get number(){return Number(this.n)/Number(this.d)}
 toString(){return this.d===1n?String(this.n):`${this.n}/${this.d}`}
}
const zero=new Rational(0n),one=new Rational(1n),two=new Rational(2n),three=new Rational(3n);
export function parse(text){const s=String(text).trim();if(s.length>64)throw Error('Use at most 64 characters per affinity.');let v;if(/^-?\d{1,24}(\/\d{1,24})?$/.test(s)){const [n,d='1']=s.split('/');v=new Rational(n,d)}else if(/^-?\d{1,12}\.\d{1,12}$/.test(s)){const [n,d]=s.split('.');v=new Rational(BigInt(n+d),10n**BigInt(d.length))}else throw Error('Enter a fraction such as 3/5 or a decimal such as 0.6.');if(v.n>v.d||v.n< -v.d)throw Error('Use an affinity between −1 and 1.');return v}
const sum=v=>v.reduce((a,b)=>a.add(b),zero);
export function diagnose(texts){if(texts.length!==3)throw Error('Three affinities are required.');const e=texts.map(parse),[a,b,c]=e,t=sum(e),incident=[a.add(b),a.add(c),b.add(c)],negative=e.some(x=>x.n<0n),det=one.add(two.mul(a).mul(b).mul(c)).sub(a.mul(a)).sub(b.mul(b)).sub(c.mul(c));const raw={literal:null,normalized_literal:null,figure:null,guard:null,uniform:[one.div(three),one.div(three),one.div(three)]};if(t.n!==0n){raw.literal=incident.map(v=>one.sub(v.div(two.mul(t))));raw.normalized_literal=raw.literal.map(v=>v.div(two));raw.figure=incident.map(v=>one.sub(v.div(t)));if(!negative)raw.guard=raw.figure}const logits=incident.map(v=>-v.number),top=Math.max(...logits),exp=logits.map(v=>Math.exp(v-top)),den=exp.reduce((a,b)=>a+b,0);const softmax=exp.map(v=>v/den);const methods={};for(const [name,values]of Object.entries(raw)){const mass=values?sum(values):null;methods[name]={values:values?.map(String)??null,defined:values!==null,valid:values!==null&&values.every(v=>v.n>=0n)&&mass.toString()==='1',mass:mass?.toString()??null}}methods.softmax={values:softmax,defined:true,valid:true,mass:softmax.reduce((a,b)=>a+b,0)};return{edges:e.map(String),negative_input:negative,zero_total:t.n===0n,gram_determinant:String(det),gram_psd:det.n>=0n,methods}}
