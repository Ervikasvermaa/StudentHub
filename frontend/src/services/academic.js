import {API_URL} from './config.js';
const prefix='studenthub-academic-';
const keys=['attendance','exams','calendar','notices','myprofile'];
const cache={};
async function request(key,method='GET',rows){const r=await fetch(API_URL.replace(/\/$/,'')+'/academic/'+key,{method,headers:{'Content-Type':'application/json'},...(rows?{body:JSON.stringify(rows)}:{})});const data=await r.json();if(!r.ok)throw Error(data.message||'Academic request failed');return data;}
export async function loadAcademic(){if(API_URL){const values=await Promise.all(keys.map(k=>request(k)));keys.forEach((k,i)=>cache[k]=values[i]);}}
export function read(key){return API_URL?structuredClone(cache[key]||[]):JSON.parse(localStorage.getItem(prefix+key)||'[]');}
export async function write(key,rows){if(API_URL){await request(key,'PUT',rows);cache[key]=rows;}else localStorage.setItem(prefix+key,JSON.stringify(rows));}
export async function add(key,item){await write(key,[...read(key),{...item,id:crypto.randomUUID?.()||String(Date.now())}]);}
export async function drop(key,id){await write(key,read(key).filter(r=>r.id!==id));}
export function csv(name,rows){if(!rows.length){alert('No records to export');return;}const keys=Object.keys(rows[0]).filter(k=>k!=='id');const q=v=>'"'+String(v??'').replace(/^[=+@-]/,"'$&").replaceAll('"','""')+'"';const url=URL.createObjectURL(new Blob([keys.join(',')+'\n'+rows.map(r=>keys.map(k=>q(r[k])).join(',')).join('\n')],{type:'text/csv'}));const a=document.createElement('a');a.href=url;a.download=name+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);}
