import fs from 'node:fs';
import assert from 'node:assert/strict';
import {diagnose,parse} from './site/math.mjs';
const rows=JSON.parse(fs.readFileSync(new URL('./first-results/records.json',import.meta.url)));
for(const r of rows){const d=diagnose(r.edges);for(const field of ['negative_input','zero_total','gram_determinant','gram_psd'])assert.equal(d[field],r[field],r.id+field);for(const [name,m]of Object.entries(d.methods)){const expected=r.methods[name];assert.equal(m.defined,expected.defined);assert.equal(m.valid,expected.valid);if(name==='softmax')assert(m.values.every((v,i)=>Math.abs(v-expected.values[i])<1e-12));else assert.deepEqual(m.values,expected.values,r.id+name)}}
for(const v of ['1/0','1/2/3','Infinity','0x10','2','-2','<script>','1e-2',''])assert.throws(()=>parse(v));assert.equal(String(parse('-0.125')),'-1/8');assert.equal(String(parse('0.000')),'0');console.log(JSON.stringify({saved_cases_checked:rows.length,all_six_methods_match:true,invalid_parser_cases:9,decimal_cases:2}));
