import assert from "node:assert/strict";
import test from "node:test";
import {contextFor,endpointFor,localOrDirect} from "./providers.mjs";
test("local and compatible endpoints must be explicit",()=>{
 assert.equal(endpointFor("ollama","https://example.org/"),"http://127.0.0.1:11434/v1/chat/completions");
 for(const address of ["http://api.example.org/v1/chat/completions","https://me:secret@example.org/chat/completions","https://example.org/chat/completions?key=x","https://example.org/elsewhere"])assert.throws(()=>endpointFor("compatible",address));
 assert.equal(endpointFor("compatible","https://api.example.org/v1/chat/completions"),"https://api.example.org/v1/chat/completions");
});
test("only bounded context travels to the selected endpoint",async t=>{
 const history=Array.from({length:6},(_,i)=>({role:i%2?"assistant":"user",content:"fixture"+i}));
 const messages=contextFor(history,"test");
 assert.equal(messages.length,5);
 assert.equal(messages[0].content,"fixture2");
 assert.throws(()=>contextFor([],"x".repeat(2900)));
 let calls=0;
 t.mock.method(globalThis,"fetch",async(url,init)=>{
  calls++;assert.equal(url,"https://api.example.org/chat/completions");
  assert.equal(init.redirect,"error");assert.equal(init.credentials,"omit");assert.equal(init.headers.Authorization,"Bearer dummy");
  assert.deepEqual(JSON.parse(init.body).messages,messages);
  return Response.json({choices:[{message:{content:"done"}}]});
 });
 assert.equal(await localOrDirect({kind:"compatible",url:"https://api.example.org/chat/completions",model:"demo",key:"dummy"},messages),"done");
 assert.equal(calls,1);
});
test("provider errors do not expose response bodies",async t=>{
 t.mock.method(globalThis,"fetch",async()=>new Response("hidden detail",{status:403}));
 await assert.rejects(localOrDirect({kind:"compatible",url:"https://api.example.org/chat/completions",model:"demo"},[]),e=>e.message.includes("403")&&!e.message.includes("hidden detail"));
});
