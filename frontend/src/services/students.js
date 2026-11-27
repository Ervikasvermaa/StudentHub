import {API_URL} from './config.js'; import {seed} from '../data/seed.js';
const key='studenthub-pro-records';
export const cloud=Boolean(API_URL);
function local(){return JSON.parse(localStorage.getItem(key)||JSON.stringify(seed));}
async function request(path='',method='GET',body){const r=await fetch(API_URL.replace(/\/$/,'')+'/students'+path,{method,headers:{'Content-Type':'application/json'},...(body?{body:JSON.stringify(body)}:{})});const data=await r.json();if(!r.ok)throw Error(data.message||'Request failed');return data;}
export async function list(){return cloud?request():local();}
export async function save(item,edit){if(cloud)return request(edit?'/'+encodeURIComponent(item.roll):'',edit?'PUT':'POST',item);const rows=local();const i=rows.findIndex(x=>x.roll===item.roll);if(!edit&&i>=0)throw Error('Roll number already exists');if(edit&&i<0)throw Error('Student not found');if(edit)rows[i]=item;else rows.push(item);localStorage.setItem(key,JSON.stringify(rows));}
export async function remove(roll){if(cloud)return request('/'+encodeURIComponent(roll),'DELETE');localStorage.setItem(key,JSON.stringify(local().filter(x=>x.roll!==roll)));}
