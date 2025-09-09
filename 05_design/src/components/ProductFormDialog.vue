<template>
  <div class="dialog-overlay" @click.self="$emit('close')">
    <div class="dialog-content form-dialog">
      <div class="dialog-header">
        <h2 class="dialog-title">{{ title }}</h2>
        <button @click="$emit('close')" class="dialog-close">
          <XIcon class="icon-close" />
        </button>
      </div>
      
      <div class="dialog-body">
        <form @submit.prevent="handleSubmit">
          <div class="form-group">
            <label class="form-label">Product Name</label>
            <input
              v-model="formData.name"
              type="text"
              :placeholder="product ? formData.name : 'Enter product name'"
              class="input"
              required
            />
          </div>
          
          <div class="form-group">
            <label class="form-label">Description</label>
            <textarea
              v-model="formData.description"
              :placeholder="product ? formData.description || 'Enter product description' : 'Enter product description'"
              class="input textarea"
              rows="3"
            ></textarea>
          </div>
          
          <div class="form-group">
            <label class="form-label">Price ($)</label>
            <input
              v-model.number="formData.price"
              type="number"
              step="0.01"
              min="0"
              :placeholder="product ? formData.price.toString() : '0.00'"
              class="input"
              required
            />
          </div>
          
          <div class="form-group">
            <label class="form-label">Stock</label>
            <input
              v-model.number="formData.stock"
              type="number"
              min="0"
              :placeholder="product ? formData.stock.toString() : '0'"
              class="input"
              required
            />
          </div>
        </form>
      </div>
      
      <div class="dialog-footer">
        <button @click="$emit('close')" type="button" class="btn btn-secondary">
          Cancel
        </button>
        <button @click="handleSubmit" type="submit" class="btn btn-primary">
          {{ product ? 'Update Product' : 'Add Product' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, watch } from 'vue'
import XIcon from './icons/XIcon.vue'

export default {
  name: 'ProductFormDialog',
  components: {
    XIcon
  },
  props: {
    title: {
      type: String,
      required: true
    },
    product: {
      type: Object,
      default: null
    }
  },
  emits: ['close', 'save'],
  setup(props, { emit }) {
    const formData = ref({
      name: '',
      description: '',
      price: 0,
      stock: 0
    })

    // Initialize form data when product changes
    watch(() => props.product, (newProduct) => {
      if (newProduct) {
        formData.value = {
          name: newProduct.name || '',
          description: newProduct.description || '',
          price: newProduct.price || 0,
          stock: newProduct.stock || 0
        }
      } else {
        formData.value = {
          name: '',
          description: '',
          price: 0,
          stock: 0
        }
      }
    }, { immediate: true })

    const handleSubmit = () => {
      if (!formData.value.name.trim()) {
        return
      }
      
      emit('save', {
        name: formData.value.name.trim(),
        description: formData.value.description.trim() || null,
        price: Number(formData.value.price),
        stock: Number(formData.value.stock)
      })
    }

    return {
      formData,
      handleSubmit
    }
  }
}
</script>
