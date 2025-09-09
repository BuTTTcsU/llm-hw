<template>
  <div class="product-card">
    <div class="product-header">
      <h4 class="product-title">{{ product.name }}</h4>
    </div>
    
    <div class="product-content">
      <p class="product-description">
        {{ product.description || 'No description available.' }}
      </p>
      
      <div class="product-meta">
        <span class="product-stock">Stock: {{ product.stock }}</span>
        <span class="product-price">${{ formatPrice(product.price) }}</span>
      </div>
    </div>

    <div class="product-actions">
      <button @click="$emit('addToCart', product)" class="btn btn-primary add-to-cart-btn" :disabled="product.stock === 0">
        <PlusIcon class="icon" />
        Add to Cart
      </button>
      <div class="action-buttons">
        <button @click="$emit('view', product)" class="btn btn-secondary">
          <EyeIcon class="icon" />
          View
        </button>
        <button @click="$emit('edit', product)" class="btn btn-secondary">
          <EditIcon class="icon" />
          Edit
        </button>
        <button @click="$emit('delete', product)" class="btn btn-destructive">
          <TrashIcon class="icon" />
        </button>
      </div>
    </div>
  </div>
</template>

<script>
import EyeIcon from './icons/EyeIcon.vue'
import EditIcon from './icons/EditIcon.vue'
import TrashIcon from './icons/TrashIcon.vue'
import PlusIcon from './icons/PlusIcon.vue'

export default {
  name: 'ProductCard',
  components: {
    EyeIcon,
    EditIcon,
    TrashIcon,
    PlusIcon
  },
  props: {
    product: {
      type: Object,
      required: true
    }
  },
  emits: ['view', 'edit', 'delete', 'addToCart'],
  methods: {
    formatPrice(price) {
      return Number(price).toFixed(2)
    }
  }
}
</script>
