import * as React from "react"
import { addPropertyControls, ControlType } from "framer"

type PortfolioImage={url:string;title:string;alt:string}
type ViewerProps={items:PortfolioImage[];index:number;change:(index:number)=>void;close:()=>void}
const viewerCSS=`
dialog.jn-image-viewer{box-sizing:border-box;margin:auto;padding:0;max-width:min(1160px,96vw);width:fit-content;max-height:96dvh;border:1px solid #cdcdcd;border-radius:7px;overflow:auto;background:#fcfcfc;color:#242424;font:500 15px/1.4 "Source Sans 3",Geist,Arial,sans-serif}
dialog.jn-image-viewer::backdrop{background:rgba(254,254,254,.92)}dialog.jn-image-viewer .jv-toolbar{display:flex;align-items:center;gap:6px;flex-wrap:wrap;padding:7px 12px;border-bottom:1px solid #e8e8e8;background:#f9f9f9}dialog.jn-image-viewer .jv-position{margin-right:auto;color:#515151;font:500 13px/1.4 ui-monospace,monospace}dialog.jn-image-viewer button{background:transparent;color:#2b2b2b;font:inherit;border:1px solid #d2d2d2;border-radius:3px;min-width:44px;min-height:44px;padding:5px 10px;cursor:pointer}dialog.jn-image-viewer button:focus-visible{outline:2px solid #2b6fd0}dialog.jn-image-viewer img{display:block;margin:auto;object-fit:contain;width:auto;max-width:100%;height:auto;max-height:69dvh;min-height:0;border-radius:0}dialog.jn-image-viewer figure{margin:0}dialog.jn-image-viewer .jv-caption{background:#f9f9f9;padding:12px 16px;border-top:1px solid #e8e8e8;display:grid;gap:3px;max-width:85ch;color:#252525}dialog.jn-image-viewer .jv-caption strong{font:600 16px/1.3 "Source Sans 3",Geist,Arial,sans-serif}dialog.jn-image-viewer .jv-caption span{font:400 14px/1.45 "Source Sans 3",Geist,Arial,sans-serif;color:#4a4a4a}
@media(max-width:600px){dialog.jn-image-viewer{width:96vw}dialog.jn-image-viewer img{max-height:62dvh}}
`
function ImageViewer({items,index,change,close}:ViewerProps){
 const dialog=React.useRef<HTMLDialogElement>(null)
 const start=React.useRef<{x:number;y:number}|null>(null)
 React.useEffect(()=>{
  const element=dialog.current,focused=document.activeElement as HTMLElement|null
  element?.showModal()
  return ()=>{if(element?.open)element.close();if(focused?.isConnected)focused.focus({preventScroll:true})}
 },[])
 const image=items[index]
 function step(delta:number){change((index+items.length+delta)%items.length)}
 function onKey(e:React.KeyboardEvent){if(e.key==="ArrowRight"||e.key==="ArrowLeft"){e.preventDefault();step(e.key==="ArrowRight"?1:-1)}}
 return <dialog ref={dialog} className="jn-image-viewer" aria-label="Project image viewer" onCancel={e=>{e.preventDefault();close()}} onClick={e=>{if(e.target===dialog.current)close()}} onKeyDown={onKey}><style>{viewerCSS}</style>
 <div className="jv-toolbar"><span className="jv-position" aria-live="polite">Image {index+1} / {items.length}</span><button type="button" aria-label="Previous full-size image" onClick={()=>step(-1)}>←</button><button type="button" aria-label="Next full-size image" onClick={()=>step(1)}>→</button><button autoFocus type="button" onClick={close}>Close</button></div>
 <figure><img src={image.url} alt={image.alt} onTouchStart={e=>{start.current=e.touches.length===1?{x:e.touches[0].clientX,y:e.touches[0].clientY}:null}} onTouchCancel={()=>{start.current=null}} onTouchEnd={e=>{const origin=start.current;start.current=null;if(!origin||e.touches.length)return;const dx=e.changedTouches[0].clientX-origin.x,dy=e.changedTouches[0].clientY-origin.y;if(Math.abs(dx)>55&&Math.abs(dx)>Math.abs(dy)*1.5)step(dx<0?1:-1)}}/><figcaption className="jv-caption"><strong>{image.title}</strong>{image.alt!==image.title&&<span>{image.alt}</span>}</figcaption></figure></dialog>
}
function useViewerReady(){
 const [ready,setReady]=React.useState(false)
 React.useEffect(()=>setReady(true),[])
 return ready
}
function canOpenViewer(e:React.MouseEvent<HTMLAnchorElement>){
 return !e.metaKey&&!e.ctrlKey&&!e.shiftKey&&!e.altKey&&typeof HTMLDialogElement!=="undefined"&&typeof HTMLDialogElement.prototype.showModal==="function"
}


type Screen = { title: string; alt: string; url: string }
type Props = { project: string; style?: React.CSSProperties }
const media: Record<string, Screen> = {
  "nt-01-home": {
    "title": "Home",
    "alt": "The Home screen shows three of four study visits completed, above the turtle’s campus scene.",
    "url": "https://framerusercontent.com/images/xHs34YtRt3B8EJa0WrPmjBAVkc.webp"
  },
  "nt-02-history": {
    "title": "History",
    "alt": "A day in College Park with four visited places, three trips and a mapped route.",
    "url": "https://framerusercontent.com/images/mhkCAnjvA67JKBsV8p27j65Yo.webp"
  },
  "nt-03-goals": {
    "title": "Weekly goals",
    "alt": "The Goals screen lists weekly targets for studying, exercise and getting to class.",
    "url": "https://framerusercontent.com/images/df3JUiCT3FjggPpX0wQjhr7YAk.webp"
  },
  "nt-04-friends": {
    "title": "Friends",
    "alt": "Two friends share a six-week gym streak in the Community tab.",
    "url": "https://framerusercontent.com/images/gTeNWlI1Ebo8Pm5uk5bKiDxU.webp"
  },
  "nt-05-groups": {
    "title": "Groups",
    "alt": "Study Circle ranks third in the weekly group leaderboard.",
    "url": "https://framerusercontent.com/images/HP0Etngnk66jDETK5cN4XsTkItI.webp"
  },
  "nt-06-board": {
    "title": "Place boards",
    "alt": "The McKeldin Library board shows a campus event and example posts.",
    "url": "https://framerusercontent.com/images/l5ubIT1DWw2vR9e8ijHcAOCRqD8.webp"
  },
  "nt-07-map": {
    "title": "Campus map",
    "alt": "The map shows example events and study spots around College Park.",
    "url": "https://framerusercontent.com/images/RJiILCnq2WhSCCdTH9lFCyTuIKc.webp"
  },
  "nt-08-shop": {
    "title": "Turtle closet",
    "alt": "The Closet screen previews a football outfit on the NoTestudo turtle.",
    "url": "https://framerusercontent.com/images/BMOaoWeVTVrDrSMsaxGTZDIIa8.webp"
  },
  "nx-teacher": {
    "title": "Teacher dashboard",
    "alt": "Work extension teacher view for a sample biology class, with writing evidence and follow-up labels.",
    "url": "https://framerusercontent.com/images/De6Why0wypNSf5HcNs1bK3y4cg.jpg"
  },
  "nx-replay": {
    "title": "Writing replay",
    "alt": "Writing replay for a sample assignment, showing the session timeline and a highlighted paste.",
    "url": "https://framerusercontent.com/images/HWdeONzaO1EjP99r23425E70zI.jpg"
  },
  "game-day": {
    "title": "game-day",
    "alt": "The NoTestudo team and guests in xFoundry’s suite at the Maryland–UCLA game on September 26, 2026.",
    "url": "https://framerusercontent.com/images/y4QLaqO8iSDNO1vqQjmMmLMM9hk.jpg"
  },
  "idea-factory": {
    "title": "idea-factory",
    "alt": "Speakers on stage at the University of Maryland Idea Factory launch on October 1, 2026.",
    "url": "https://framerusercontent.com/images/QHNHxDM0W6Av8xiIURH2ulMfigI.jpg"
  }
}
const appScreens = ["nt-01-home", "nt-02-history", "nt-03-goals", "nt-04-friends", "nt-05-groups", "nt-06-board", "nt-07-map", "nt-08-shop"]
const nexusScreens = ["nx-teacher", "nx-replay"]
const linkedIn = "https://www.linkedin.com/posts/marchonward_game-day-in-xfoundrys-suite-on-september-activity-7518657537769054208-PZJ5"
const stories = [
    {image: "game-day", date: "September 26, 2026", title: "Game day in xFoundry’s suite", caption: "xFoundry invited our campus pilot team to the Maryland–UCLA game in College Park.", label: "Read on LinkedIn", href: linkedIn},
    {image: "idea-factory", date: "October 1, 2026", title: "On stage at the Idea Factory", caption: "My co-founder Dominic Liriano represented xFoundry at the Clark School’s Idea Factory launch.", label: "Read the story", href: "https://notestudo.com/magazine/dom-speaks-at-idea-factory-launch"},
]
function thumb(url: string, size: number) {
    return url + "?scale-down-to=" + size
}
const css = `
@media(scripting:enabled){[data-viewer-link][aria-disabled=true]{pointer-events:none}}

.jn-gallery{box-sizing:border-box;width:100%;min-width:0;position:relative;padding:clamp(16px,3.3vw,42px);container-type:inline-size;font-family:"Source Sans 3",Geist,Inter,Arial,sans-serif;color:#fafafa;background:#242424;--line:#606060;--accent:#357edd;--ink:#fafafa;--muted:#dddddd}
.jn-gallery.nx{background:#232323;--line:#375095;--accent:#213b9a;--ink:#f5f5f5;--muted:#d2d2d2;color:var(--ink)}
.jn-gallery *{box-sizing:border-box}
.jn-gallery h2,.jn-gallery h3,.jn-gallery p,.jn-gallery figure{margin:0;color:inherit}
.jn-gallery h2{font:650 clamp(26px,4.6cqw,46px)/1.04 "Source Sans 3",Geist,Inter,Arial,sans-serif;letter-spacing:-.055em}
.jn-gallery h3{font:650 clamp(20px,2.9cqw,29px)/1.08 "Source Sans 3",Geist,Inter,Arial,sans-serif;letter-spacing:-.042em}
.jn-gallery .section-head{display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;margin-bottom:24px}
.jn-gallery .context,.jn-gallery time{display:block;font:600 12px/1.5 ui-monospace,monospace;color:var(--muted);margin:0 0 8px}
.jn-gallery .text-link{display:inline-flex;align-items:center;min-height:44px;gap:6px;color:var(--accent);font-weight:650;font-size:15px;text-decoration:underline;text-underline-offset:4px}
.jn-gallery .text-link:hover{text-decoration-thickness:2px}
.jn-gallery .screens{display:grid;gap:20px 15px;grid-template-columns:repeat(4,minmax(0,1fr))}
.jn-gallery.nx .screens{grid-template-columns:1fr;gap:26px}
.jn-gallery .screen{display:block;color:var(--ink);text-decoration:none;font-size:15px;line-height:1.25;font-weight:600}
.jn-gallery .shot{background:#e4f2ff;padding:clamp(6px,1.1cqw,14px);border:1px solid var(--line);border-radius:12px;display:block}
.jn-gallery.nx .shot{background:#dce3f8;padding:clamp(8px,2cqw,18px)}
.jn-gallery .shot img{width:100%;height:auto;display:block;border-radius:9px;aspect-ratio:1206 / 2622;background:white}
.jn-gallery.nx .shot img{aspect-ratio:auto;border-radius:5px}
.jn-gallery .caption{display:flex;gap:6px;justify-content:space-between;padding:8px 0}
.jn-gallery .arrow{flex:none;color:var(--accent)}
.jn-gallery a:hover .shot,.jn-gallery a:focus-visible .shot{border-color:var(--accent)}
.jn-gallery a:focus-visible,.jn-gallery button:focus-visible{outline:3px solid #3672d1;outline-offset:3px}
.jn-gallery .stories{border-top:1px solid var(--line);padding-top:28px;margin-top:32px}
.jn-gallery .story-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.jn-gallery .photo{display:block;overflow:hidden;border-radius:9px;margin-bottom:14px;background:#3b3b3b}
.jn-gallery .photo img{width:100%;display:block;aspect-ratio:16/10;object-fit:cover}
.jn-gallery .story-grid p{font:400 15px/1.48 "Source Sans 3",Geist,Inter,Arial,sans-serif;margin:8px 0 0}
@container(max-width:640px){.jn-gallery .screens{grid-template-columns:repeat(2,minmax(0,1fr))}.jn-gallery .section-head{margin-bottom:16px;gap:6px 14px}}
@container(max-width:470px){.jn-gallery .story-grid{grid-template-columns:1fr}.jn-gallery .context{font-size:11px}.jn-gallery .screen{font-size:14px}.jn-gallery .screens{gap:10px}.jn-gallery .photo img{aspect-ratio:auto}}
.jn-gallery .screen{border:1px solid var(--line);border-radius:5px;overflow:hidden;background:#212121}
.jn-gallery .screen .shot{padding:0;border:0;border-radius:0;overflow:hidden;aspect-ratio:1/1.07}
.jn-gallery .screen .shot img{display:block;width:100%;height:100%;object-fit:cover;object-position:center 20%;border-radius:0;aspect-ratio:auto}
.jn-gallery.nt .shot[data-shot="nt-01-home"] img{object-position:center 72%}
.jn-gallery.nt .shot[data-shot="nt-07-map"] img{object-position:center 50%}
.jn-gallery.nt .shot[data-shot="nt-08-shop"] img{object-position:center 28%}
.jn-gallery .screen .caption{padding:9px 12px 10px;min-height:40px;border-top:1px solid var(--line);align-items:center}
.jn-gallery.nx .screen .shot{aspect-ratio:1.85}
.jn-gallery.nx .screen .shot img{height:auto;width:112%;max-width:none;object-fit:initial;margin-left:-4%}
.jn-gallery .caption small{display:block;font:460 11px/1.4 ui-monospace,Menlo,monospace;margin-top:3px;color:var(--muted)}
.jn-gallery .screen:hover,.jn-gallery .screen:focus-visible{border-color:var(--accent)}

/* Site theme: dark surfaces to match the rest of jaidenwin.com */
.jn-gallery,.jn-gallery.nx{color:#262626;background:#fbfbfb;--line:#ededed;--accent:#2b6fd0;--ink:#262626;--muted:#707070;border-top:1px solid #eeeeee;border-bottom:1px solid #eeeeee}
.jn-gallery .context,.jn-gallery time{font-family:'Cascadia Mono',ui-monospace,monospace;font-weight:500;letter-spacing:.02em}
.jn-gallery h2{letter-spacing:-.045em}
.jn-gallery .shot,.jn-gallery.nx .shot{background:#f8f8f8}
.jn-gallery .screen{background:#f9f9f9;border-color:#ededed;transition:border-color .2s ease,transform .25s ease}
.jn-gallery .screen:hover{transform:translateY(-2px)}
.jn-gallery .shot img{background:#fcfcfc}
.jn-gallery.nx .screen .shot{aspect-ratio:auto;padding:clamp(8px,1.6cqw,14px)}
.jn-gallery.nx .screen .shot img{width:100%;height:auto;margin:0;border-radius:4px}
.jn-gallery .photo{background:#f8f8f8}
.jn-gallery a:focus-visible,.jn-gallery button:focus-visible{outline:2px solid #2b6fd0}
.jn-gallery .stories{border-top-color:#ededed}
.jn-gallery .story-grid p{color:#484848}
@media (prefers-reduced-motion:reduce){.jn-gallery .screen{transition:none}.jn-gallery .screen:hover{transform:none}}

`

/**
 * @framerIntrinsicWidth 850
 * @framerSupportedLayoutWidth any-prefer-fixed
 * @framerSupportedLayoutHeight auto
 */
export default function ProjectGallery({ project = "", style }: Props) {
    const ready=useViewerReady()
    const key = project.toLowerCase()
    const nt = key === "notestudo"
    const [selected,setSelected]=React.useState<number|null>(null)
    if (!nt && key !== "nexus") return null
    const galleryKeys=nt?appScreens:nexusScreens
    const screens = galleryKeys.map(k => media[k])
    function openImage(e:React.MouseEvent<HTMLAnchorElement>,index:number){
        if(!canOpenViewer(e))return
        e.preventDefault()
        setSelected(index)
    }
    return <section id="product-gallery" className={"jn-gallery "+(nt ? "nt" : "nx")} style={style} aria-label={nt ? "NoTestudo project gallery" : "Nexus project gallery"}>
        <style>{css}</style>
        <div className="section-head">
            <div><p className="context">{nt ? "Development preview · iPhone build 22 · example data" : "2026 school pilot · Sample classroom"}</p>
                <h2>{nt ? "Inside NoTestudo" : "Inside the Work extension"}</h2></div>
            <a className="text-link" href={nt ? "https://notestudo.com/" : "https://trynexus.cc/nexus/demo"}>{nt ? "Visit NoTestudo" : "Explore the Nexus demo"} <span aria-hidden="true">↗</span></a>
        </div>
        <div className="screens">{screens.map((image,index) => <a className="screen" data-viewer-link="" aria-disabled={!ready} key={image.url} href={image.url} aria-label={"Open full-size image: "+image.title} onClick={e=>openImage(e,index)}>
            <span className="shot" data-shot={galleryKeys[index]}><img loading="lazy" decoding="async" src={thumb(image.url,nt ? 512 : 2048)} alt={image.alt}/></span>
            <span className="caption"><span>{image.title}<small>{nt?"iPhone · build 22":"Sample class"}</small></span><span className="arrow" aria-hidden="true">⤢</span></span>
        </a>)}</div>
        {nt && <div className="stories"><div className="section-head"><h2>From the campus pilot</h2><a className="text-link" href="https://www.linkedin.com/feed/update/urn:li:activity:7523376176136962048/">App update on LinkedIn <span aria-hidden="true">↗</span></a></div>
            <div className="story-grid">{stories.map(story=><article key={story.image}>
                <a className="photo" href={story.href} aria-label={story.title}><img loading="lazy" src={thumb(media[story.image].url,1024)} alt={media[story.image].alt}/></a>
                <time>{story.date}</time><h3>{story.title}</h3><p>{story.caption}</p>
                <a className="text-link" href={story.href}>{story.label} <span aria-hidden="true">↗</span></a>
            </article>)}</div></div>}
        {selected!==null&&<ImageViewer items={screens} index={selected} change={setSelected} close={()=>setSelected(null)}/>}
    </section>
}
addPropertyControls(ProjectGallery,{project:{type:ControlType.String,title:"Project",defaultValue:"NoTestudo"}})
