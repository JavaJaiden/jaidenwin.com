import * as React from "react"
import {addPropertyControls,ControlType} from "framer"

const projects:Record<string,{title:string;description:string;image:string;alt:string}>={"feedguard":{"title":"FeedGuard","description":"A testbench waveform where a duplicate and a gap get flagged, with the validator’s source and full test run.","image":"https://framerusercontent.com/images/2hlFygbamBVGtyGWjaRib6nEqvc.webp","alt":"Three recorded packet arrivals. Messages 106 and 107 are held until 103 through 105 arrive, then accepted on replay."},"rally":{"title":"Rally","description":"One UART request and reply from the board testbench, with the controller’s source and full test run.","image":"https://framerusercontent.com/images/DHegTTnaAoCqhfNNXROPp3ozes.webp","alt":"Ball trajectory, paddle and ball position at frame 335 of the recorded SystemVerilog simulation."},"gnss-acquisition":{"title":"GNSS receiver","description":"The correlation surface from a simulated GPS signal, with the acquisition source and the model’s output.","image":"https://framerusercontent.com/images/fyfPzUMSkETHXXhdbNsk57zLw.webp","alt":"Nine detections in the simulated receiver sweep. Satellite 26 is highlighted at zero Doppler."},"zengo":{"title":"Grounded Flight Box","description":"Inspect the original fiber-optic bench and oscilloscope photographs.","image":"https://framerusercontent.com/images/Gi8A6TxpMogM7t6PPWwRwtIzv8w.webp","alt":"Oscilloscope and test bench during development"}}
const indexDates:Record<string,string>={"rally":"September 2026","gnss-acquisition":"September 2026 · Receiver verification","zengo":"July 2025 – present · Innovation Lab","feedguard":"September 2026"}
const css=`
.jn-lab{width:100%;min-width:0;box-sizing:border-box;font:400 15px/1.5 "Source Sans 3",Geist,Arial,sans-serif;color:#242424;text-align:left}.jn-lab *{box-sizing:border-box}.jn-lab a{color:inherit}.jn-lab a:focus-visible{outline:2px solid #2b6fd0;outline-offset:-3px}
.jn-lab .case-period{margin:4px 0 14px;color:#4c4c4c;font:500 14px/1.5 ui-monospace,Menlo,monospace}.jn-lab .jn-finder .result-period{display:block;color:#5b5b5b;font:460 12px/1.4 ui-monospace,Menlo,monospace;margin-top:2px}.jn-lab .lab-body small{font:470 12px/1.4 ui-monospace,monospace;color:#5f5f5f}.jn-lab .lab-index{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,270px),1fr));gap:18px}
.jn-lab .lab-card{display:flex;flex-direction:column;color:#242424;text-decoration:none;background:#f9f9f9;border:1px solid #e3e3e3;overflow:hidden}.jn-lab .lab-card:hover{border-color:#6d6d6d}.jn-lab img{width:100%;height:auto;display:block}.jn-lab .lab-card img{aspect-ratio:16/9;object-fit:cover}.jn-lab .lab-body{padding:16px 18px 18px;display:flex;flex-direction:column;gap:5px;flex:1}.jn-lab .lab-body strong{font-size:22px;letter-spacing:-.04em}.jn-lab .lab-body p{margin:0 0 7px;color:#535353}.jn-lab .lab-body span,.jn-lab .quick a,.jn-lab .case-nav a{color:#2b6fd0;text-underline-offset:4px}.jn-lab .lab-body span{margin-top:auto;text-decoration:underline}
.jn-lab .project-actions{display:flex;flex-wrap:wrap;gap:8px}.jn-lab .project-actions a{min-height:44px;display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border:1px solid #dadada;text-decoration:none;color:#232323;font-size:14px}.jn-lab .project-actions a:first-child{background:#357edd;border-color:#357edd;color:#fcfcfc}.jn-lab .experience-entry{display:flex;align-items:center;justify-content:center;min-height:44px;width:fit-content;margin:auto;padding:0 18px;background:#357edd;color:#fcfcfc;text-decoration:none;font-weight:550}.jn-lab .quick,.jn-lab .case-nav{display:flex;align-items:center;flex-wrap:wrap;gap:0px 18px}.jn-lab .quick{justify-content:center;border-block:1px solid #e5e5e5}.jn-lab .quick strong{font:500 13px/1.3 ui-monospace,monospace;color:#515151}.jn-lab .quick a,.jn-lab .case-nav a{display:inline-flex;align-items:center;min-height:44px}.jn-lab .case-nav{margin:0 0 8px}.jn-lab .case-cover{margin:0}
`
type Match={slug:string;name:string;cover:string;period:string}
function getMatches(query:string){
 const terms=query.toLowerCase().trim().split(/\s+/)
 const matches=new Map<string,Match>()
 document.querySelectorAll<HTMLElement>(".project-actions[data-case-key]").forEach(el=>{
  if(!el.getClientRects().length)return
  const slug=el.dataset.caseKey||"",name=el.dataset.caseTitle||"",cover=el.dataset.caseCover||"",period=el.dataset.period||""
  if(!slug||!name||matches.has(slug))return
  const card=el.closest('[data-framer-name="Horizontal Card"]')
  const words=[name,slug,card?.textContent||""].join(" ").toLowerCase()
  if(terms.every(term=>words.includes(term)))matches.set(slug,{slug,name,cover,period})
 })
 return [...matches.values()]
}
function ProjectFinder(){
 const [query,setQuery]=React.useState(""),[matches,setMatches]=React.useState<Match[]>([])
 const input=React.useRef<HTMLInputElement>(null),fieldId=React.useId()
 const [ready,setReady]=React.useState(false);React.useEffect(()=>setReady(true),[])
 React.useEffect(()=>{
  if(!query.trim())return
  let timer:number|undefined
  function update(){setMatches(prev=>{const next=getMatches(query);return next.length===prev.length&&next.every((r,i)=>prev[i].slug===r.slug&&prev[i].cover===r.cover)?prev:next})}
  function defer(){window.clearTimeout(timer);timer=window.setTimeout(update,35)}
  update()
  const observer=new MutationObserver(defer)
  // Framer updates the CMS list when either native filter changes.
  const root=input.current?.closest("main")||document.body
  observer.observe(root,{childList:true,subtree:true})
  return()=>{observer.disconnect();window.clearTimeout(timer)}
 },[query])
 function clear(){setQuery("");input.current?.focus()}
 return <section className="jn-finder" aria-label="Find a case study"><label htmlFor={fieldId}><span>Find a case study</span></label><div className="jf-input"><input id={fieldId} disabled={!ready} ref={input} type="search" value={query} placeholder="Search titles, tools, or topics" onChange={e=>setQuery(e.target.value)} onKeyDown={e=>{if(e.key==="Escape")clear()}}/>{query&&<button type="button" aria-label="Clear project search" onClick={clear}>Clear</button>}</div>
 {query.trim()?<><span role="status" className="jf-count">{matches.length===0?"No matches in the current project selection.":matches.length===1?"1 matching case study":matches.length+" matching case studies"}</span><ul>{matches.map(r=><li key={r.slug}><a href={"/project/"+r.slug}>{r.cover&&<img src={r.cover+(r.cover.includes("?")?"&":"?")+"scale-down-to=512"} alt=""/>}<span>{r.name}<small className="result-period">{r.period}</small></span><b aria-hidden="true">→</b></a></li>)}</ul></>:<a className="jf-hardware" href="/exploration">Browse the FPGA projects →</a>}</section>
}
const finderCSS=`
@media(scripting:enabled){.jn-lab .project-actions[data-pending]{visibility:hidden}}
.jn-lab .jn-finder{border-block:1px solid #e3e3e3;background:#f9f9f9;padding:15px clamp(14px,3.3cqw,28px);text-align:left}.jn-lab .jn-finder label>span{display:block;margin:0 0 8px;color:#242424;font:550 16px/1.3 "Source Sans 3",Geist,Arial,sans-serif}.jn-lab .jf-input{display:flex;gap:6px}.jn-lab .jf-input input{min-width:0;width:100%;flex:1;min-height:44px;border:1px solid #c2c2c2;border-radius:3px;background:#fcfcfc;color:#232323;padding:8px 12px;font:400 16px/1.4 "Source Sans 3",Geist,sans-serif}.jn-lab .jf-input input::placeholder{color:#696969}.jn-lab .jf-input button,.jn-lab .jf-hardware{min-height:44px;display:inline-flex;align-items:center;color:#2b6fd0}.jn-lab .jf-input button{background:transparent;border:1px solid #d3d3d3;border-radius:3px;padding:0 10px;cursor:pointer}.jn-lab .jf-count{display:block;color:#565656;margin:9px 0 3px;font-size:13px}.jn-lab .jn-finder ul{padding:0;margin:0;list-style:none}.jn-lab .jn-finder li a{display:flex;align-items:center;gap:12px;border-top:1px solid #e9e9e9;padding:8px 0;min-height:44px;text-decoration:none}.jn-lab .jn-finder li a:hover span{text-decoration:underline}.jn-lab .jn-finder li img{width:72px;height:44px;object-fit:cover;border:1px solid #e0e0e0;border-radius:2px}.jn-lab .jn-finder li b{color:#2b6fd0;margin-left:auto}.jn-lab .case-nav a{min-height:44px}
`

function ProjectActions({slug,title,image,preview,period}:{slug:string;title:string;image?:string;preview:string;period:string}){
 const [ready,setReady]=React.useState(false)
 React.useEffect(()=>setReady(true),[])
 return <div className="project-actions" data-pending={ready?undefined:""} data-period={period} data-case-key={slug} data-case-title={title} data-case-cover={image}>
  <a href={"/project/"+slug}>Open case study <span aria-hidden="true">→</span></a>
  {preview&&<a href={preview}>Project preview <span aria-hidden="true">↗</span></a>}
 </div>
}

type Props={mode?:string;project?:string;name?:string;cover?:{src:string;srcSet?:string;alt?:string};preview?:string;period?:string;style?:React.CSSProperties}
/**
 * @framerSupportedLayoutWidth any-prefer-fixed
 * @framerSupportedLayoutHeight auto
 */
export default function PortfolioArt({mode="Explore",project="",name="",cover,preview="",period="",style}:Props){
 const slug=project.toLowerCase(),hardware=projects[slug],product=slug==="nexus"||slug==="notestudo"
 const previewHref=preview.replace(/^https?:\/\/(www\.)?jaidenwin\.com(?=\/)/,"");
 const path=(k:string)=>"/project/"+k
 return <div className="jn-lab" data-portfolio-mode={mode} style={style}><style>{css+finderCSS}</style>{mode==="Contact"?<nav className="quick" aria-label="Contact Jaiden"><a href="https://www.linkedin.com/in/jaidennguyen/">Connect with me on LinkedIn ↗</a></nav>:mode==="Actions"?<ProjectActions slug={slug} title={name} image={cover?.src} preview={previewHref} period={period}/>:mode==="Home"?<a className="experience-entry" href="#work-experience">My experience</a>:mode==="Explore"?<div className="lab-index">{Object.entries(projects).map(([k,p])=><a className="lab-card" key={k} href={path(k)}><img src={p.image+"?scale-down-to=1024"} alt={p.alt} width={1280} height={720}/><div className="lab-body"><strong>{p.title}</strong><small>{indexDates[k]}</small><p>{p.description}</p><span>Open case study →</span></div></a>)}</div>:mode==="Card"?<ProjectFinder/>:mode==="Project"?<>{period&&<p className="case-period">{period}</p>}<nav className="case-nav" aria-label="Case study sections"><a href={hardware?"#interactive-demo":product?"#product-gallery":"#project-mockup"}>{hardware?(slug==="zengo"?"Inspect the bench":"Source & tests"):product?"View product gallery":"View project gallery"} ↓</a><a href="#approach">Approach ↓</a><a href="#solution">Problems solved ↓</a><a href="#lesson-learned">Tradeoffs ↓</a><a href="/my-works">All projects</a></nav>{!hardware&&cover?.src&&<figure className="case-cover"><img src={cover.src} srcSet={cover.srcSet} alt={cover.alt||name} width={1280} height={720}/></figure>}</>:null}</div>
}
addPropertyControls(PortfolioArt,{mode:{type:ControlType.Enum,options:["Home","Project","Card","Explore","Contact","Actions"],defaultValue:"Explore"},project:{type:ControlType.String,title:"Project slug",defaultValue:"feedguard"},name:{type:ControlType.String,title:"Project title"},cover:{type:ControlType.ResponsiveImage,title:"Project image"},preview:{type:ControlType.Link,title:"Preview"},period:{type:ControlType.String,title:"Project period",defaultValue:""}})
