// Site logic shared with the Node test suite. All readings are synthetic.
const stations=['Mesa','Orchard','River']
const limit=5
function reading(t,i,spikes){
  const wave=Math.sin(t/4+i)+Math.cos(t/8+i)
  const boost=spikes.some(([start,station])=>station===i && t>=start && t<start+6)
  return {minute:t,station:stations[i],ppm:+(1.4+i*.38+wave*.36+(boost?6.8:0)).toFixed(2),
    mph:+(6+wave*2).toFixed(1),bearing:(220+Math.round(wave*39)+i*30)%360}
}
function summarize(series,threshold){
  let peak=0,total=0,alerts=0,active=false,mean=null,high=0
  series.forEach(({ppm},i)=>{
    peak=Math.max(peak,ppm)
    total+=ppm
    if(i<4)return
    mean=series.slice(i-4,i+1).reduce((a,b)=>a+Math.round(b.ppm*100),0)/500
    if(mean>=threshold){high++;if(!active)alerts++}
    active=mean>=threshold
  })
  return {peak,average:total/series.length,alerts,active,mean,high}
}
function csv(series){
  return ['minute,station,tvoc_ppm,wind_mph,wind_deg',...series.flat().map(d=>[d.minute,d.station,d.ppm,d.mph,d.bearing].join(','))].join('\n')
}
// Explicit aliases keep each retrieved passage explainable.
const concepts=[
 ['reporting','regulatory','compliance','reports','reporting','report preparation','environmental reports'],
 ['automation','automation','automate','automated','scripting','python','manual tasks'],
 ['systems','database','workflow','workflows','business systems','process improvement','power apps','operations tracking'],
 ['product','product','roadmap','lifecycle','launch','commercialization','air guardian','go to market','mvp','product development'],
 ['delivery','implementation','deployments','deployment','rollout','delivery','release','releases','field adoption','project management'],
 ['partners','vendors','vendor','suppliers','supplier','third party','partners','manufacturer','manufacturers','external developers','stakeholders','contracts'],
 ['quality','firmware','sensors','data quality','quality assurance','testing','integration','hardware'],
 ['leadership','leadership','supervision','direct reports','mentor','mentoring','mentored','people management','team size','manage teams'],
 ['tools','skills','stack','technologies','tools','sql','aws','excel','sharepoint','power bi','spotfire','microsoft access'],
 ['communication','education','degree','university','journalism','broadcasting','media','radio','communications']
]
const evidenceTags=[[0,1],[2],[3,4],[5,6],[7],[8],[9]]
function normalize(s){return ' '+s.toLowerCase().replace(/[^a-z0-9]+/g,' ').trim()+' '}
function matchLine(q){
  let text=normalize(q).replaceAll(' direct reports ',' supervision ')
  let hits=concepts.map(([name,...aliases],id)=>({id,name,term:aliases.find(a=>text.includes(' '+a+' '))})).filter(x=>x.term)
  let ids=evidenceTags.map((tags,i)=>({i,n:hits.filter(h=>tags.includes(h.id)).length})).filter(x=>x.n).sort((a,b)=>b.n-a.n).map(x=>x.i)
  const flags=q.match(/\b(?:pmp|scrum|csm|mba|master'?s|certifi\w*|kubernetes|salesforce|jira|saas|azure|security clearance|\d+\+?\s*(?:years?|yrs?))\b/gi)||[]
  return {ids,hits,flags}
}
if(typeof module!=='undefined')module.exports={reading,summarize,csv,matchLine}
