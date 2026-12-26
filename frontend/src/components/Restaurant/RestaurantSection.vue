<script setup>
const menuItems = [
  {
    name: 'Shiro',
    category: 'Ethiopian favorites',
    description: 'Slow-cooked chickpea stew with aromatic spices, served with injera.',
    image: 'https://images.unsplash.com/photo-1547592180-85f173990554?auto=format&fit=crop&w=900&q=85',
    imageAlt: 'Freshly prepared meal with vegetables and grains',
  },
  {
    name: 'Doro Wat',
    category: 'Ethiopian favorites',
    description: 'Spiced chicken stew with egg, served with injera.',
    image: 'https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&w=900&q=85',
    imageAlt: 'Savory oven-baked meal ready to serve',
  },
  {
    name: 'Beef Tibs',
    category: 'From the grill',
    description: 'Sauteed beef with onions, peppers, and herbs.',
    image: 'https://images.unsplash.com/photo-1544025162-d76694265947?auto=format&fit=crop&w=900&q=85',
    imageAlt: 'Grilled meat with fresh herbs',
  },
  {
    name: 'Asella Breakfast',
    category: 'Breakfast',
    description: 'Eggs, fresh bread, seasonal fruit, and Ethiopian coffee.',
    image: 'https://images.unsplash.com/photo-1533089860892-a7c6f0a88666?auto=format&fit=crop&w=900&q=85',
    imageAlt: 'Breakfast with eggs, bread, and fresh fruit',
  },
]
</script>

<template>
  <section id="restaurant" class="restaurant-section">
    <div class="section-heading">
      <div>
        <span class="section-label">03 — DINING</span>
        <h2>Good food, <span class="muted">good company.</span></h2>
      </div>
    </div>
    <p class="restaurant-intro">
      Explore Ethiopian favorites and freshly prepared dishes at Soljam.
    </p>
    <div class="menu-grid">
      <article v-for="item in menuItems" :key="item.name" class="menu-card">
        <img class="menu-image" :src="item.image" :alt="item.imageAlt" loading="lazy" />
        <div class="menu-card-content">
          <span class="menu-category">{{ item.category }}</span>
          <h3>{{ item.name }}</h3>
          <p>{{ item.description }}</p>
        </div>
      </article>
    </div>
    <p class="menu-note">Menu items are samples and may vary.</p>
  </section>
</template>
