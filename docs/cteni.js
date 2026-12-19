document.addEventListener("click", e=>{
 const img=e.target.closest(".original img")
 if(!img||!window.HTMLDialogElement)return
 e.preventDefault()
 const d=document.createElement("dialog")
 d.className="zoom"
 const close=document.createElement("button")
 close.textContent="Zavřít ×"
 d.append(close,img.cloneNode())
 document.body.append(d)
 d.onclick=()=>d.close()
 d.onclose=()=>d.remove()
 d.showModal()
})

const ustni = Array.from(document.querySelectorAll("details.ustni"))
const vse = document.querySelector(".trenink .vse")
if (vse && ustni.length) {
  function aktualizovat() {
    vse.textContent = ustni.every(el => el.open) ? "Sbalit vše" : "Rozbalit vše"
  }
  vse.hidden = false
  vse.addEventListener("click", () => {
    const otevrit = !ustni.every(el => el.open)
    ustni.forEach(el => { el.open = otevrit })
    aktualizovat()
  })
  ustni.forEach(el => el.addEventListener("toggle", aktualizovat))
  function otevritOdkaz() {
    const selected = document.getElementById(location.hash.slice(1))
    if (ustni.includes(selected)) selected.open = true
  }
  otevritOdkaz()
  window.addEventListener("hashchange", otevritOdkaz)
  let predTiskem = []
  window.addEventListener("beforeprint", () => {
    predTiskem = ustni.map(el => el.open)
    ustni.forEach(el => { el.open = true })
  })
  window.addEventListener("afterprint", () => {
    ustni.forEach((el,i) => { el.open = predTiskem[i] })
  })
}

const rezim = document.querySelector(".rezim")
if (rezim) {
  const vyklady = [...document.querySelectorAll("details.vyklad")]
  const [strucne, podrobne] = rezim.querySelectorAll("button")
  function stavVykladu() {
    strucne.setAttribute("aria-pressed", vyklady.every(el => !el.open))
    podrobne.setAttribute("aria-pressed", vyklady.every(el => el.open))
  }
  function nastavitVyklad(otevrit) {
    vyklady.forEach(el => { el.open = otevrit })
    stavVykladu()
  }
  strucne.addEventListener("click", () => nastavitVyklad(false))
  podrobne.addEventListener("click", () => nastavitVyklad(true))
  vyklady.forEach(el => el.addEventListener("toggle", stavVykladu))
  stavVykladu()
  rezim.hidden = false
}
