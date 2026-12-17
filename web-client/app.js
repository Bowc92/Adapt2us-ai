import {contextFor,endpointFor,localOrDirect} from "./providers.mjs";
const el=id=>document.getElementById(id);
const hosted=location.origin==="https://ai.adapt2us.com";
const dialog=el("settings"),choice=el("provider"),thread=el("thread"),input=el("message");
let active=null,history=[],request,server={};
const report=text=>{el("notice").textContent=text;};
const details={
 browser:"Use an already installed browser model. No download is started. Requires browser support.",
 ollama:"Uses http://127.0.0.1:11434 on this computer. Choose an installed model. Allow this origin in Ollama and use a local model with cloud features disabled.",
 compatible:"Enter the full URL of an endpoint that supports the chat completions API and browser access. A key stays in this tab and goes directly to the endpoint you choose.",
 server:"Only the server operator has an internal seat. Open ADAPT2US AI Code on the Windows server. The code expires in three minutes. A new sign-in ends the previous session."
};
const label={browser:"Browser AI",ollama:"Ollama",compatible:"My AI",server:"Server AI"};
async function gateway(path,body,signal=AbortSignal.timeout(9000)){
 if(!hosted)throw Error("This connection is only available on the operator's site.");
 const resp=await fetch("/v1/"+path,{method:body?"POST":"GET",headers:body?{"Content-Type":"application/json"}:{},
  body:body?JSON.stringify(body):undefined,cache:"no-store",redirect:"error",signal});
 const data=await resp.json();
 if(!resp.ok)throw Error(data.error||"Service unavailable.");
 return data;
}
function settings(){
 const mode=choice.value;
 el("detail").textContent=details[mode];
 el("endpoint-fields").hidden=!["compatible","ollama"].includes(mode);
 el("address").hidden=el("secret").hidden=mode!=="compatible";
 el("endpoint").disabled=mode!=="compatible";
 el("server-fields").hidden=mode!=="server";
 el("code-label").hidden=!!server.signedIn;
 el("logout").hidden=!server.signedIn;
 el("light").textContent=server.ready?"Online · ready for questions":server.online?"Connected · waiting for capacity":"Server unavailable";
 el("privacy").textContent=mode==="compatible"?"Recent messages go to this provider. It may retain them or charge for usage. Use a restricted personal key only.":mode==="server"?"Recent messages travel through Cloudflare to the private model on the Windows server. Avoid sensitive information.":"Recent messages go to the selected model on this device.";
 el("warning").textContent="";
}
function clear(){
 history=[];thread.replaceChildren();input.value="";el("save").disabled=true;
 el("main").classList.remove("talking");el("intro").hidden=false;report("");
}
function activate(c){
 if(active)clear();
 active=c;el("connected").textContent=c?label[c.kind]:"Connect AI";
 el("connect").classList.toggle("active",!!c);
 el("target").textContent=c?(c.model?c.model+" · "+new URL(c.url).hostname:label[c.kind]):"Choose a connection before sending";
}
async function check(){
 try{server=await gateway("status");}catch{server={};}
 if(dialog.open&&choice.value==="server")settings();
}
function open(){
 el("code").value=el("key").value="";
 if(active)choice.value=active.kind;
 settings();dialog.showModal();if(hosted)check();
}
el("server-option").hidden=!hosted;
el("close").onclick=()=>dialog.close();
dialog.onclose=()=>{el("code").value=el("key").value="";};
el("connect").onclick=open;
choice.onchange=()=>{el("key").value=el("code").value="";settings();};
el("logout").onclick=async()=>{
 try{await gateway("logout",{});server.signedIn=false;if(active?.kind==="server")activate(null);settings();}
 catch{el("warning").textContent="Sign-out unavailable. Retry before leaving a shared device.";}
};
el("providers").onsubmit=async e=>{
 e.preventDefault();el("use").disabled=true;el("warning").textContent="";
 try{
  const kind=choice.value,c={kind};
  if(history.length&&!confirm("Clear this conversation and change connection?"))return;
  if(kind==="server"){
   if(!server.signedIn){await gateway("login",{code:el("code").value});server.signedIn=true;}
  }else if(kind==="browser"){
   if(!globalThis.LanguageModel||await LanguageModel.availability()!=="available")throw Error("No installed browser model was found. You can connect Ollama or your own endpoint.");
  }else{
   c.model=el("model").value.trim();
   if(!c.model)throw Error("Enter an installed model name.");
   c.url=endpointFor(kind,el("endpoint").value.trim());
   if(kind==="compatible"){
    if(!confirm("Send your messages and optional key directly to "+new URL(c.url).origin+"? Your provider may charge for use."))return;
    c.key=el("key").value.trim();
   }
  }
  activate(c);dialog.close();input.focus();
 }catch(e){el("warning").textContent=e instanceof TypeError?"Check that your browser allows this connection.":e.message;}
 finally{el("use").disabled=false;}
};
el("clear").onclick=()=>{if(!history.length||confirm("Clear the current conversation?")){clear();input.focus();}};
el("save").onclick=()=>{
 const link=document.createElement("a");
 link.href=URL.createObjectURL(new Blob([history.map(m=>m.role.toUpperCase()+"\n"+m.content).join("\n\n")],{type:"text/plain"}));
 link.download="conversation.txt";link.click();setTimeout(()=>URL.revokeObjectURL(link.href),1000);
};
function add(role,content){
 const article=document.createElement("article"),name=document.createElement("b"),copy=document.createElement("p");
 article.className=role;name.textContent=role==="user"?"You":label[active.kind];
 copy.textContent=content;article.append(name,copy);thread.append(article);
 return article;
}
for(const button of el("ideas").querySelectorAll("button"))button.onclick=()=>{input.value=button.dataset.prompt;input.focus();};
el("stop").onclick=()=>request?.abort();
input.onkeydown=e=>{if(e.key==="Enter"&&!e.shiftKey&&!e.isComposing){e.preventDefault();el("chat").requestSubmit();}};
el("chat").onsubmit=async e=>{
 e.preventDefault();
 if(request)return;
 if(!active){open();return;}
 const text=input.value.trim();if(!text)return;
 if(history.length>=60){report("Export this chat and start a new one to continue.");return;}
 let messages;try{messages=contextFor(history,text);}catch(error){report(error.message);return;}
 request=new AbortController();
 const signal=AbortSignal.any([request.signal,AbortSignal.timeout(65000)]);
 el("intro").hidden=true;el("main").classList.add("talking");
 input.disabled=el("clear").disabled=el("connect").disabled=el("send").hidden=true;el("stop").hidden=false;
 const question=add("user",text);input.value="";report("Waiting for "+label[active.kind]+"…");
 window.scrollTo(0,document.body.scrollHeight);
 try{
  const answer=active.kind==="server"?(await gateway("chat",{messages},signal)).answer:await localOrDirect(active,messages,signal);
  signal.throwIfAborted();
  if(typeof answer!=="string"||!answer.trim()||answer.length>30000)throw Error("No usable text was returned. Try a shorter question.");
  const reply=add("assistant",answer);
  history.push({role:"user",content:text},{role:"assistant",content:answer});
  el("save").disabled=false;report("Only recent turns are sent. Export to keep a copy.");
  reply.scrollIntoView({block:"start"});
 }catch(error){
  question.remove();input.value=text;
  if(!history.length){el("intro").hidden=false;el("main").classList.remove("talking");}
  report(signal.aborted?"Stopped waiting. The model may finish the current request.":error instanceof TypeError?"Could not connect. Check the endpoint and browser permissions.":error.message);
 }finally{
  request=null;input.disabled=el("clear").disabled=el("connect").disabled=el("send").hidden=false;el("stop").hidden=true;input.focus({preventScroll:true});
 }
};
if(hosted)check().then(()=>{if(!active&&!dialog.open&&server.signedIn)activate({kind:"server"});});
