<script setup lang="ts"></script>
<template>
  <article class="prose max-w-none">
    <ContentDoc />
  </article>
</template>

<style scoped>
article.prose {
  background: linear-gradient(135deg, #e0f7fa, #e0f2f1); /* celeste + verde agua suave */
  padding: 2rem;
  border-radius: 1.5rem;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.08);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

article.prose:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 28px rgba(0, 0, 0, 0.12);
}

article.prose h1,
article.prose h2,
article.prose h3 {
  color: #00695c;
  font-weight: 700;
}

/* Texto */
article.prose p {
  color: #37474f;
  line-height: 1.7;
  margin-bottom: 1rem;
}

/* Listas en columnas */
article.prose ul,
article.prose ol {
  padding-left: 1.5rem;
  margin: 1rem 0;
  column-gap: 2rem;
}

/* Por defecto en 1 columna (móvil) */
article.prose ul,
article.prose ol {
  column-count: 1;
}

/* En pantallas medianas: 2 columnas */
@media (min-width: 768px) {
  article.prose ul,
  article.prose ol {
    column-count: 2;
  }
}

/* En pantallas grandes: 3 columnas */
@media (min-width: 1200px) {
  article.prose ul,
  article.prose ol {
    column-count: 3;
  }
}

article.prose li {
  break-inside: avoid;
  margin-bottom: 0.5rem;
  position: relative;
}

article.prose li::before {
  content: "✔";
  color: #009688;
  position: absolute;
  left: -1.2rem;
}

article.prose a {
  color: #0288d1;
  font-weight: 600;
  text-decoration: none;
  border-bottom: 2px solid transparent;
  transition: border-color 0.2s ease, color 0.2s ease;
}

article.prose a:hover {
  color: #01579b;
  border-color: #0288d1;
}

article.prose strong {
  color: #004d40;
}

article.prose img {
  border-radius: 1rem;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.1);
  margin: 1.5rem auto;
}
</style>
