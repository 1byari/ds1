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

// Při tisku zahrneme i poznámky z přednášek, pak obnovíme čtenářův výběr.
const poznamky = document.querySelectorAll(".osnova ~ details")
let zavrene = []
window.addEventListener("beforeprint", () => {
  zavrene = Array.from(poznamky).filter(el => !el.open)
  zavrene.forEach(el => { el.open = true })
})
window.addEventListener("afterprint", () => {
  zavrene.forEach(el => { el.open = false })
})
