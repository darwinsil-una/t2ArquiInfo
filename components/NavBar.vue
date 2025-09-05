<script setup lang="ts"></script>
<template>
  <nav class="navbar">
    <div class="container">
      <NuxtLink to="/" class="logo">💻 Laptops</NuxtLink>
      <div class="links">
        <NuxtLink to="/brand">Por Marca</NuxtLink>
        <NuxtLink to="/os">Por Sistema Operativo</NuxtLink>
        <NuxtLink to="/screen">Por Tamaño de Pantalla</NuxtLink>
        <NuxtLink to="/processor">Por Procesador</NuxtLink>
      </div>
    </div>
  </nav>
</template>

<style scoped>
/* Barra principal */
.navbar {
  position: sticky;
  top: 0;
  z-index: 50;
  width: 100%;
  background: rgba(255, 255, 255, 0.85);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid #e5e7eb;
  box-shadow: 0 2px 6px rgba(0,0,0,0.05);
  transition: background 0.3s ease, box-shadow 0.3s ease;
}

/* Contenedor */
.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0.75rem 1.25rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}

/* Logo */
.logo {
  font-weight: 700;
  font-size: 1.25rem;
  color: #0f172a;
  text-decoration: none;
  transition: color 0.2s ease;
}

.logo:hover {
  color: #0284c7; /* celeste */
}

/* Links */
.links {
  display: flex;
  gap: 1.25rem;
  font-size: 0.95rem;
}

.links a {
  color: #374151;
  text-decoration: none;
  font-weight: 500;
  position: relative;
  padding-bottom: 2px;
  transition: color 0.2s ease;
}

.links a:hover {
  color: #0284c7;
}

/* Indicador activo */
.links a.router-link-active {
  color: #0284c7;
  font-weight: 600;
}

.links a.router-link-active::after {
  content: "";
  position: absolute;
  left: 0;
  bottom: -3px;
  width: 100%;
  height: 2px;
  background: linear-gradient(90deg, #3b82f6, #06b6d4);
  border-radius: 2px;
}

/* Responsive */
@media (max-width: 768px) {
  .links {
    gap: 0.75rem;
    font-size: 0.85rem;
    flex-wrap: wrap;
  }
}
</style>
ñ