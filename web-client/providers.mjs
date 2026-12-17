export function endpointFor(kind,address){
 if(kind==="ollama")return "http://127.0.0.1:11434/v1/chat/completions";
 if(kind!=="compatible")throw Error("Choose a model connection.");
 let u;
 try{u=new URL(address);}catch{throw Error("Enter a full chat completions URL.");}
 const local=["localhost","127.0.0.1","[::1]"].includes(u.hostname);
 if((u.protocol!=="https:"&&!(local&&u.protocol==="http:"))||u.username||u.password||u.search||u.hash||
    !u.pathname.endsWith("/chat/completions"))throw Error("Use an HTTPS chat completions URL or a local loopback URL. Put the key in its own field.");
 return u.href;
}
export function contextFor(messages,text){
 const enc=new TextEncoder();
 const list=[{role:"user",content:text}];
 const cost=m=>enc.encode(m.content).length;
 if(cost(list[0])>2800)throw Error("Please shorten the message.");
 for(let i=messages.length-2;i>=0&&list.length<5;i-=2){
  const a=messages[i],b=messages[i+1];
  if(a.content.length>1800||b.content.length>1800||[a,b,...list].reduce((n,m)=>n+cost(m),0)>2800)break;
  list.unshift(a,b);
 }
 return list;
}
export async function localOrDirect(connection,messages,signal){
 if(connection.kind==="browser"){
  if(!globalThis.LanguageModel||await LanguageModel.availability()!=="available")throw Error("This browser has no ready on-device model. Try Ollama or another endpoint.");
  const session=await LanguageModel.create({signal});
  try{return await session.prompt(messages,{signal});}finally{session.destroy();}
 }
 const headers={"Content-Type":"application/json"};
 if(connection.key)headers.Authorization="Bearer "+connection.key;
 const resp=await fetch(connection.url,{method:"POST",body:JSON.stringify({model:connection.model,messages,stream:false,max_tokens:512}),
   headers,signal,credentials:"omit",referrerPolicy:"no-referrer",redirect:"error",cache:"no-store"});
 if(!resp.ok)throw Error("Model returned HTTP "+resp.status+". Check its address, model name and access settings.");
 const reader=resp.body.getReader(),decoder=new TextDecoder();let size=0,raw="";
 try{
  for(;;){const {done,value}=await reader.read();if(done)break;
    size+=value.byteLength;if(size>262144)throw Error("The response was too large.");
    raw+=decoder.decode(value,{stream:true});
  }
 }finally{await reader.cancel().catch(()=>{});}
 let data;try{data=JSON.parse(raw+decoder.decode());}catch{throw Error("Expected a chat completions JSON response.");}
 return data?.choices?.[0]?.message?.content;
}
