<template>
  <div class="dialog-overlay" @click.self="$emit('close')">
    <div class="dialog-content delete-dialog">
      <div class="dialog-header">
        <h2 class="dialog-title">Delete Product</h2>
        <button @click="$emit('close')" class="dialog-close">
          <XIcon class="icon-close" />
        </button>
      </div>
      
      <div class="dialog-body">
        <p class="delete-message">
          Are you sure you want to delete "{{ product.name }}"? This action cannot be undone.
        </p>
      </div>
      
      <div class="dialog-footer">
        <button @click="$emit('close')" type="button" class="btn btn-secondary">
          Cancel
        </button>
        <button @click="$emit('confirm')" type="button" class="btn btn-destructive">
          Delete Product
        </button>
      </div>
    </div>
  </div>
</template>

<script>
import XIcon from './icons/XIcon.vue'

export default {
  name: 'DeleteConfirmDialog',
  components: {
    XIcon
  },
  props: {
    product: {
      type: Object,
      required: true
    }
  },
  emits: ['close', 'confirm']
}
</script>
