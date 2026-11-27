<script setup>
import { ref, computed, onMounted, onBeforeUnmount } from 'vue'
import HomePage from './pages/HomePage.vue'
import StudyPlanPage from './pages/StudyPlanPage.vue'
const path = ref(location.pathname)
const page = computed(() => path.value.endsWith('/study-plan') ? 'plan' : 'home')
function navigate(target) { history.pushState({}, '', target === 'plan' ? '/study-plan' : '/'); path.value = location.pathname; window.scrollTo(0, 0) }
function pop() { path.value = location.pathname }
onMounted(() => window.addEventListener('popstate', pop))
onBeforeUnmount(() => window.removeEventListener('popstate', pop))
</script>
<template><HomePage v-if="page==='home'" @navigate="navigate"/><StudyPlanPage v-else @navigate="navigate"/></template>
