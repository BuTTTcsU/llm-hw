<template>
  <div class="dialog-overlay" @click.self="$emit('close')">
    <div class="dialog-content product-details">
      <div class="dialog-header">
        <h2 class="dialog-title">Product Details</h2>
        <button @click="$emit('close')" class="dialog-close">
          <XIcon class="icon-close" />
        </button>
      </div>
      
      <div class="dialog-body">
        <div class="product-details-content">
          <h3 class="product-details-title">{{ product.name }}</h3>
          <p class="product-details-description">
            {{ product.description || 'No description available.' }}
          </p>
        </div>
        
        <div class="product-details-separator"></div>
        
        <div class="product-details-meta">
          <div class="product-details-item">
            <span class="product-details-label">Price:</span>
            <span class="product-details-price">${{ formatPrice(product.price) }}</span>
          </div>
          
          <div class="product-details-item">
            <span class="product-details-label">Stock:</span>
            <span class="product-details-value">{{ product.stock }} units</span>
          </div>
          
          <div class="product-details-item">
            <span class="product-details-label">Product ID:</span>
            <span class="product-details-id">{{ product.id }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import XIcon from './icons/XIcon.vue'

export default {
  name: 'ProductDetailsDialog',
  components: {
    XIcon
  },
  props: {
    product: {
      type: Object,
      required: true
    }
  },
  emits: ['close'],
  methods: {
    formatPrice(price) {
      return Number(price).toFixed(2)
    }
  }
}
</script>
