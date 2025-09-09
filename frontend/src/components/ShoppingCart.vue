<template>
  <div class="shopping-cart" :class="{ 'minimized': isMinimized }">
    <div class="cart-header" @click="toggleMinimized">
      <div class="cart-header-content">
        <h3 class="cart-title">Shopping Cart</h3>
        <span class="cart-count">({{ cartItems.length }} items)</span>
      </div>
      <button class="minimize-btn" :class="{ 'rotated': isMinimized }">
        <svg class="icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M18 15l-6-6-6 6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
      </button>
    </div>
    
    <div class="cart-content" v-show="!isMinimized">
      <div v-if="cartItems.length === 0" class="empty-cart">
        <p>Your cart is empty</p>
      </div>
      
      <div v-else>
        <div v-for="item in cartItems" :key="item.id" class="cart-item">
          <div class="cart-item-info">
            <h4 class="cart-item-name">{{ item.product.name }}</h4>
            <p class="cart-item-price">${{ formatPrice(item.product.price) }}</p>
          </div>
          
          <div class="cart-item-controls">
            <div class="quantity-controls">
              <button @click="updateQuantity(item.id, item.quantity - 1)" 
                      class="btn btn-secondary quantity-btn" 
                      :disabled="item.quantity <= 1">
                -
              </button>
              <span class="quantity">{{ item.quantity }}</span>
              <button @click="updateQuantity(item.id, item.quantity + 1)" 
                      class="btn btn-secondary quantity-btn"
                      :disabled="item.quantity >= item.product.stock">
                +
              </button>
            </div>
            
            <button @click="removeFromCart(item.id)" class="btn btn-destructive remove-btn">
              <TrashIcon class="icon" />
            </button>
          </div>
        </div>
        
        <div class="cart-footer">
          <div class="cart-total">
            <strong>Total: ${{ formatPrice(cartTotal) }}</strong>
          </div>
          <button @click="checkout" class="btn btn-primary checkout-btn" :disabled="cartItems.length === 0">
            Checkout
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'
import TrashIcon from './icons/TrashIcon.vue'

const API_BASE_URL = 'http://localhost:8000'

export default {
  name: 'ShoppingCart',
  components: {
    TrashIcon
  },
  setup() {
    const cartItems = ref([])
    const isMinimized = ref(false)

    const cartTotal = computed(() => {
      return cartItems.value.reduce((total, item) => {
        return total + (item.product.price * item.quantity)
      }, 0)
    })

    const toggleMinimized = () => {
      isMinimized.value = !isMinimized.value
    }

    const fetchCartItems = async () => {
      try {
        const response = await axios.get(`${API_BASE_URL}/cart/`)
        cartItems.value = response.data
      } catch (error) {
        console.error('Error fetching cart items:', error)
      }
    }

    const updateQuantity = async (cartItemId, newQuantity) => {
      if (newQuantity < 1) return
      
      try {
        await axios.put(`${API_BASE_URL}/cart/${cartItemId}`, {
          quantity: newQuantity
        })
        await fetchCartItems()
      } catch (error) {
        console.error('Error updating cart item:', error)
        alert('Error updating cart item. Please try again.')
      }
    }

    const removeFromCart = async (cartItemId) => {
      try {
        await axios.delete(`${API_BASE_URL}/cart/${cartItemId}`)
        await fetchCartItems()
      } catch (error) {
        console.error('Error removing cart item:', error)
        alert('Error removing cart item. Please try again.')
      }
    }

    const checkout = async () => {
      try {
        await axios.post(`${API_BASE_URL}/cart/checkout`)
        await fetchCartItems()
        alert('Checkout successful! Your order has been processed.')
      } catch (error) {
        console.error('Error during checkout:', error)
        alert('Error during checkout. Please try again.')
      }
    }

    const formatPrice = (price) => {
      return Number(price).toFixed(2)
    }

    onMounted(() => {
      fetchCartItems()
    })

    return {
      cartItems,
      cartTotal,
      isMinimized,
      toggleMinimized,
      updateQuantity,
      removeFromCart,
      checkout,
      formatPrice,
      fetchCartItems
    }
  }
}
</script>
