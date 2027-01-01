/* A single visible document load, no URL, referrer, cookies or visitor IDs. */
;(() => {
  'use strict'
  const origin=document.currentScript.dataset.service
  const page=document.body.dataset.page
  if(location.origin!=='https://www.x-lab.info' || window.top!==window || !page || page==='404')return
  const diagnostic=page==='numbers' && location.hash==='#audience/check'
  const pref='xlab-count-off'
  const locked=navigator.globalPrivacyControl===true || navigator.doNotTrack==='1'||window.doNotTrack==='1'
  let disabled=locked, saved=true, sent=false, state='waiting'
  try { disabled=locked||localStorage.getItem(pref)==='1' } catch { saved=false }
  const groups={
    research:'research',lineage:'research','opendigger-2':'research',atlas:'projects',archive:'projects',
    projects:'projects',insights:'publications',publications:'publications',home:'home',impact:'impact',
    news:'news',people:'people',learn:'education',agents:'agents',numbers:'numbers'
  }
  const section=page.startsWith('themes/')?'research':groups[page]||'other'
  const lang=document.documentElement.lang==='en'?'en':'zh'
  const payload=lang+'|'+section
  function notify(next) {
    state=next
    window.dispatchEvent(new Event('xlab:count'))
  }
  async function post(check) {
    const abort=new AbortController(), timer=setTimeout(()=>abort.abort(),10000)
    try {
      const response=await fetch(origin+(check?'/v1/check':'/v1/view'),{
        method:'POST',body:payload,credentials:'omit',referrerPolicy:'no-referrer',redirect:'error',
        cache:'no-store',keepalive:true,signal:abort.signal
      })
      if(!check)return response.status===204
      if(!response.ok)return false
      const report=await response.json()
      return report.mode==='check' && report.ok===true && report.included===false
    } catch { return false } finally { clearTimeout(timer) }
  }
  function visible() {
    if(sent||document.visibilityState!=='visible'||document.prerendering)return
    sent=true
    if(disabled)return notify('off')
    if(!diagnostic && navigator.webdriver)return notify('automated')
    notify(diagnostic?'checking':'sending')
    post(diagnostic).then(ok=>notify(disabled?'off':!ok?'failed':diagnostic?'verified':'received'))
  }
  if(page==='numbers') {
    window.xlabCount=Object.freeze({
      status:()=>({state,disabled,locked,saved}),
      toggle(){
        if(locked)return
        disabled=!disabled
        try {
          if(disabled)localStorage.setItem(pref,'1')
          else localStorage.removeItem(pref)
          saved=true
        } catch { saved=false }
        notify(disabled?'off':'next')
      },
      async verify(){
        if(disabled||state==='checking')return
        notify('checking')
        const ok=await post(true)
        notify(disabled?'off':ok?'verified':'checkFailed')
      }
    })
  }
  window.addEventListener('storage',e=>{
    if(e.key===pref||e.key===null){
      disabled=locked||e.newValue==='1'
      notify(disabled?'off':'next')
    }
  })
  document.addEventListener('visibilitychange',visible)
  document.addEventListener('prerenderingchange',visible)
  visible()
})()
