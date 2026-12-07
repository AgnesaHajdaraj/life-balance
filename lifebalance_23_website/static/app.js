function openModal(id){document.getElementById(id).classList.add('show')}
function closeModal(id){document.getElementById(id).classList.remove('show')}
function backdropClose(event,id){if(event.target.id===id)closeModal(id)}
document.addEventListener('keydown',event=>{if(event.key==='Escape'){document.querySelectorAll('.modal-backdrop.show').forEach(el=>el.classList.remove('show'))}});
document.querySelectorAll('form').forEach(form=>{form.addEventListener('submit',()=>{const button=form.querySelector('button[type="submit"],button:not([type])');if(button && !form.hasAttribute('onsubmit')){button.disabled=true;button.style.opacity='.7'}})});
