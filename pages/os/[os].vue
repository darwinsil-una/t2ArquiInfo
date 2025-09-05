<script setup lang="ts">
const route = useRoute()
const osName = computed(() => decodeURIComponent(String(route.params.os)))
const { data: list } = await useAsyncData(() =>
  `os-${osName.value}`,
  () => queryContent('/laptops').where({ os: osName.value }).sort({ title: 1 }).find()
)
</script>
<template>
  <section>
    <h1 class="text-2xl font-semibold mb-4">Sistema Operativo: {{ osName }}</h1>
    <ul class="space-y-2">
      <li v-for="doc in list" :key="doc._path">
        <NuxtLink :to="doc._path">{{ doc.title }}</NuxtLink>
      </li>
    </ul>
  </section>
</template>

<style scoped>
/* assets/css/general.css */
section {
  background: #f9fdfd; /* fondo muy claro */
  padding: 2rem;
  border-radius: 1rem;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.06);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

section:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 24px rgba(0, 0, 0, 0.08);
}

section h1 {
  color: #00695c; /* verde elegante */
  font-size: 1.8rem;
  font-weight: 700;
  border-bottom: 3px solid #4dd0e1; /* celeste */
  padding-bottom: 0.5rem;
  margin-bottom: 1.5rem;
}

section ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

section ul li {
  background: #ffffff;
  padding: 0.75rem 1rem;
  border-radius: 0.75rem;
  border: 1px solid #e0f2f1;
  transition: background 0.2s ease, transform 0.2s ease;
}

section ul li:hover {
  background: #e0f7fa;
  transform: translateX(4px);
}

section ul li a {
  color: #0288d1; /* celeste vivo */
  font-weight: 600;
  text-decoration: none;
  transition: color 0.2s ease;
}

section ul li a:hover {
  color: #01579b;
}

</style>