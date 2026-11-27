<script setup>
import { onMounted } from 'vue'
import legacy from '../legacy/study-plan.html?raw'
const emit=defineEmits(['navigate'])
onMounted(()=>{const doc=new DOMParser().parseFromString(legacy,'text/html');document.title=doc.title;for(const style of doc.head.querySelectorAll('style')){const copy=style.cloneNode(true);copy.dataset.vueLegacy='';document.head.append(copy)}const root=document.querySelector('#legacy-root');root.innerHTML=doc.body.innerHTML;for(const old of root.querySelectorAll('script')){const s=document.createElement('script');for(const a of old.attributes)s.setAttribute(a.name,a.value);s.textContent=old.textContent;old.replaceWith(s)}const top=document.createElement('button');top.textContent='返回主页';top.className='vue-home-return';Object.assign(top.style,{position:'fixed',right:'16px',bottom:'16px',zIndex:9999,border:'1px solid #176b4b',background:'#fff',color:'#176b4b',padding:'8px 12px',cursor:'pointer'});top.onclick=()=>emit('navigate','home');document.body.append(top)})
</script>
<template><div id="legacy-root"></div></template>
