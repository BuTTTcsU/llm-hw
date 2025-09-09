<template>
  <div class="main-layout">
    <div class="main-content">
      <div class="container">
        <!-- Page Header -->
        <div class="page-header">
          <h1 class="page-title">Product Management</h1>
          
          <!-- Search and Add Product Section -->
          <div class="search-section">
            <div class="search-container">
              <input
                v-model="searchQuery"
                type="text"
                placeholder="Search products..."
                class="input search-input"
              />
              <SearchIcon class="icon search-icon" />
            </div>
            <button @click="openAddDialog" class="btn btn-primary add-product-btn">
              <PlusIcon class="icon" />
              Add Product
            </button>
          </div>
        </div>

        <!-- Products Grid -->
        <div class="products-grid">
          <ProductCard
            v-for="product in filteredProducts"
            :key="product.id"
            :product="product"
            @view="openDetailsDialog"
            @edit="openEditDialog"
            @delete="openDeleteDialog"
            @addToCart="handleAddToCart"
          />
        </div>

        <!-- Dialogs -->
        <ProductFormDialog
          v-if="showAddDialog"
          title="Add New Product"
          :product="null"
          @close="closeAddDialog"
          @save="handleAddProduct"
        />

        <ProductFormDialog
          v-if="showEditDialog"
          title="Edit Product"
          :product="selectedProduct"
          @close="closeEditDialog"
          @save="handleEditProduct"
        />

        <ProductDetailsDialog
          v-if="showDetailsDialog"
          :product="selectedProduct"
          @close="closeDetailsDialog"
        />

        <DeleteConfirmDialog
          v-if="showDeleteDialog"
          :product="selectedProduct"
          @close="closeDeleteDialog"
          @confirm="handleDeleteProduct"
        />
      </div>
    </div>
    
    <div class="cart-sidebar">
      <ShoppingCart ref="shoppingCart" />
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'
import ProductCard from './ProductCard.vue'
import ProductFormDialog from './ProductFormDialog.vue'
import ProductDetailsDialog from './ProductDetailsDialog.vue'
import DeleteConfirmDialog from './DeleteConfirmDialog.vue'
import ShoppingCart from './ShoppingCart.vue'
import SearchIcon from './icons/SearchIcon.vue'
import PlusIcon from './icons/PlusIcon.vue'

const API_BASE_URL = 'http://localhost:8000'

export default {
  name: 'ProductManager',
  components: {
    ProductCard,
    ProductFormDialog,
    ProductDetailsDialog,
    DeleteConfirmDialog,
    ShoppingCart,
    SearchIcon,
    PlusIcon
  },
  setup() {
    const products = ref([])
    const searchQuery = ref('')
    const showAddDialog = ref(false)
    const showEditDialog = ref(false)
    const showDetailsDialog = ref(false)
    const showDeleteDialog = ref(false)
    const selectedProduct = ref(null)
    const shoppingCart = ref(null)

    const filteredProducts = computed(() => {
      if (!searchQuery.value) return products.value
      
      const query = searchQuery.value.toLowerCase()
      return products.value.filter(product => 
        product.name.toLowerCase().includes(query) ||
        (product.description && product.description.toLowerCase().includes(query))
      )
    })

    const fetchProducts = async () => {
      try {
        const response = await axios.get(`${API_BASE_URL}/products/`)
        products.value = response.data
      } catch (error) {
        console.error('Error fetching products:', error)
      }
    }

    const handleAddToCart = async (product) => {
      if (product.stock <= 0) {
        alert('This product is out of stock!')
        return
      }

      try {
        await axios.post(`${API_BASE_URL}/cart/`, {
          product_id: product.id,
          quantity: 1
        })
        
        // Refresh the cart display
        if (shoppingCart.value) {
          await shoppingCart.value.fetchCartItems()
        }
        
        // Refresh products to update stock display
        await fetchProducts()
        
        alert(`${product.name} added to cart!`)
      } catch (error) {
        console.error('Error adding to cart:', error)
        if (error.response?.data?.detail) {
          alert(error.response.data.detail)
        } else {
          alert('Error adding item to cart. Please try again.')
        }
      }
    }

    const openAddDialog = () => {
      showAddDialog.value = true
    }

    const closeAddDialog = () => {
      showAddDialog.value = false
    }

    const openEditDialog = (product) => {
      selectedProduct.value = product
      showEditDialog.value = true
    }

    const closeEditDialog = () => {
      showEditDialog.value = false
      selectedProduct.value = null
    }

    const openDetailsDialog = (product) => {
      selectedProduct.value = product
      showDetailsDialog.value = true
    }

    const closeDetailsDialog = () => {
      showDetailsDialog.value = false
      selectedProduct.value = null
    }

    const openDeleteDialog = (product) => {
      selectedProduct.value = product
      showDeleteDialog.value = true
    }

    const closeDeleteDialog = () => {
      showDeleteDialog.value = false
      selectedProduct.value = null
    }

    const handleAddProduct = async (productData) => {
      try {
        await axios.post(`${API_BASE_URL}/products/`, productData)
        await fetchProducts()
        closeAddDialog()
      } catch (error) {
        console.error('Error adding product:', error)
      }
    }

    const handleEditProduct = async (productData) => {
      try {
        await axios.put(`${API_BASE_URL}/products/${selectedProduct.value.id}`, productData)
        await fetchProducts()
        closeEditDialog()
      } catch (error) {
        console.error('Error updating product:', error)
      }
    }

    const handleDeleteProduct = async () => {
      try {
        await axios.delete(`${API_BASE_URL}/products/${selectedProduct.value.id}`)
        await fetchProducts()
        closeDeleteDialog()
      } catch (error) {
        console.error('Error deleting product:', error)
      }
    }

    onMounted(() => {
      fetchProducts()
    })

    return {
      products,
      searchQuery,
      filteredProducts,
      showAddDialog,
      showEditDialog,
      showDetailsDialog,
      showDeleteDialog,
      selectedProduct,
      shoppingCart,
      openAddDialog,
      closeAddDialog,
      openEditDialog,
      closeEditDialog,
      openDetailsDialog,
      closeDetailsDialog,
      openDeleteDialog,
      closeDeleteDialog,
      handleAddProduct,
      handleEditProduct,
      handleDeleteProduct,
      handleAddToCart
    }
  }
}
</script>
