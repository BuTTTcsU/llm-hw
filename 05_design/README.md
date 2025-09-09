# Product Management Frontend

A Vue.js frontend application for managing products, built to match the Figma design specifications exactly. This application provides a clean and intuitive interface for viewing, adding, editing, and deleting products.

## Features

- **Product Grid View**: Display products in a responsive card-based layout
- **Search Functionality**: Filter products by name and description
- **Add Products**: Create new products with name, description, price, and stock
- **Edit Products**: Update existing product information
- **View Product Details**: See detailed product information in a modal
- **Delete Products**: Remove products with confirmation dialog
- **Responsive Design**: Works on desktop and mobile devices

## Design

The UI is designed to match the Figma mockup exactly:
- Clean, minimal design with proper spacing and typography
- Consistent color scheme and button styles
- Modal dialogs for all CRUD operations
- Professional look with attention to detail

## Technology Stack

- **Vue.js 3**: Frontend framework with Composition API
- **Vite**: Build tool and development server
- **Axios**: HTTP client for API communication
- **CSS3**: Custom styling to match Figma design

## Setup and Installation

1. **Install dependencies:**
   ```bash
   npm install
   ```

2. **Start the development server:**
   ```bash
   npm run dev
   ```
   The application will be available at `http://localhost:5174`

3. **Build for production:**
   ```bash
   npm run build
   ```

## API Integration

The frontend communicates with the FastAPI backend running on `http://localhost:8000`. Make sure the FastAPI server is running before using the frontend.

### API Endpoints Used:
- `GET /products/` - Fetch all products
- `GET /products/{id}` - Fetch a specific product
- `POST /products/` - Create a new product
- `PUT /products/{id}` - Update a product
- `DELETE /products/{id}` - Delete a product

## Project Structure

```
src/
├── components/
│   ├── icons/
│   │   ├── SearchIcon.vue
│   │   ├── PlusIcon.vue
│   │   ├── EyeIcon.vue
│   │   ├── EditIcon.vue
│   │   ├── TrashIcon.vue
│   │   └── XIcon.vue
│   ├── ProductManager.vue      # Main component
│   ├── ProductCard.vue         # Product card component
│   ├── ProductFormDialog.vue   # Add/Edit product modal
│   ├── ProductDetailsDialog.vue # Product details modal
│   └── DeleteConfirmDialog.vue # Delete confirmation modal
├── App.vue                     # Root component
├── main.js                     # Application entry point
└── style.css                   # Global styles
```

## Component Details

### ProductManager.vue
Main component that manages the application state and coordinates all operations.

### ProductCard.vue
Individual product card showing name, description, price, stock, and action buttons.

### ProductFormDialog.vue
Modal form for adding new products or editing existing ones.

### ProductDetailsDialog.vue
Modal for displaying detailed product information.

### DeleteConfirmDialog.vue
Confirmation dialog for product deletion.

## Styling

The application uses custom CSS that closely matches the Figma design:
- Inter font family
- Consistent spacing and border radius
- Proper color scheme with semantic naming
- Responsive grid layout
- Professional modal dialogs

## Development

The project is set up with:
- Hot reload for development
- Component-based architecture
- Proper error handling
- Responsive design
- Clean code structure

## Browser Support

Modern browsers supporting ES6+ features:
- Chrome 70+
- Firefox 65+
- Safari 12+
- Edge 79+
