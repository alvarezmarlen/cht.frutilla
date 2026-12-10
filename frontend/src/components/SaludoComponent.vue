<script setup>
import { ref, onMounted } from "vue";

// Estado del catálogo
const products = ref([]);
const loading = ref(false);
const errorMsg = ref("");

// Estado para subir imagen y crear producto
const selectedFile = ref(null);
const uploading = ref(false);
const creating = ref(false);

const newProduct = ref({
  name: "",
  description: "",
  price: 0,
  category: "",
  is_available: true,
  image_url: ""
});

// Estado para editar producto
const editingId = ref(null);
const editForm = ref({
  name: "",
  description: "",
  price: 0,
  category: "",
  is_available: true,
  image_url: ""
});

// READ: obtener productos
async function fetchProducts() {
  loading.value = true;
  errorMsg.value = "";
  try {
    const res = await fetch("/products/");
    if (!res.ok) throw new Error(`Error al cargar productos (${res.status})`);
    products.value = await res.json();
  } catch (err) {
    errorMsg.value = err.message || "Error inesperado al cargar productos";
  } finally {
    loading.value = false;
  }
}

// Manejar selección de archivo de imagen
function onFileChange(event) {
  const file = event.target.files?.[0] || null;
  selectedFile.value = file;
}

// Subir imagen a /uploads/product-image
async function uploadImage() {
  if (!selectedFile.value) {
    alert("Selecciona primero una imagen");
    return;
  }
  uploading.value = true;
  errorMsg.value = "";
  try {
    const formData = new FormData();
    formData.append("file", selectedFile.value);

    const res = await fetch("/uploads/product-image", {
      method: "POST",
      body: formData
    });
    if (!res.ok) throw new Error(`Error al subir imagen (${res.status})`);

    const data = await res.json();
    newProduct.value.image_url = data.image_url || data.url || "";
  } catch (err) {
    errorMsg.value = err.message || "Error al subir la imagen";
  } finally {
    uploading.value = false;
  }
}

// CREATE: crear producto
async function createProduct() {
  creating.value = true;
  errorMsg.value = "";
  try {
    const res = await fetch("/products/", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(newProduct.value)
    });
    if (!res.ok) throw new Error(`Error al crear producto (${res.status})`);

    newProduct.value = {
      name: "",
      description: "",
      price: 0,
      category: "",
      is_available: true,
      image_url: ""
    };
    selectedFile.value = null;

    await fetchProducts();
  } catch (err) {
    errorMsg.value = err.message || "Error al crear producto";
  } finally {
    creating.value = false;
  }
}

// UPDATE: abrir formulario de edición
function startEdit(product) {
  editingId.value = product.id;
  editForm.value = {
    name: product.name,
    description: product.description ?? "",
    price: Number(product.price),
    category: product.category ?? "",
    is_available: Boolean(product.is_available),
    image_url: product.image_url ?? ""
  };
}

// UPDATE: cancelar edición
function cancelEdit() {
  editingId.value = null;
}

// UPDATE: guardar cambios (si tu backend usa PATCH, cambia "PUT" por "PATCH")
async function saveEdit(id) {
  errorMsg.value = "";
  try {
    const res = await fetch(`/products/${id}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(editForm.value)
    });
    if (!res.ok) throw new Error(`Error al actualizar producto (${res.status})`);

    editingId.value = null;
    await fetchProducts();
  } catch (err) {
    errorMsg.value = err.message || "Error al actualizar producto";
  }
}

// DELETE: borrar producto
async function deleteProduct(id) {
  errorMsg.value = "";
  try {
    const res = await fetch(`/products/${id}`, {
      method: "DELETE"
    });
    if (!res.ok) throw new Error(`Error al borrar producto (${res.status})`);

    if (editingId.value === id) {
      editingId.value = null;
    }
    await fetchProducts();
  } catch (err) {
    errorMsg.value = err.message || "Error al borrar producto";
  }
}

onMounted(() => {
  fetchProducts();
});
</script>

<template>
  <main style="max-width: 900px; margin: 2rem auto; font-family: sans-serif;">
    <h1>Prueba CRUD Productos — cht.frutilla</h1>

    <p v-if="errorMsg" style="color: crimson; font-weight: bold;">
      {{ errorMsg }}
    </p>

    <!-- SUBIR IMAGEN -->
    <section style="border: 1px solid #ccc; padding: 1rem; margin-bottom: 1.5rem;">
      <h2>1. Subir imagen</h2>
      <input type="file" accept="image/*" @change="onFileChange" />
      <button type="button" :disabled="uploading" @click="uploadImage">
        {{ uploading ? "Subiendo..." : "Subir imagen" }}
      </button>
      <p v-if="newProduct.image_url">
        Ruta obtenida: <code>{{ newProduct.image_url }}</code>
      </p>
    </section>

    <!-- CREAR PRODUCTO -->
    <section style="border: 1px solid #ccc; padding: 1rem; margin-bottom: 1.5rem;">
      <h2>2. Crear producto</h2>
      <form @submit.prevent="createProduct" style="display: grid; gap: 0.5rem; max-width: 450px;">
        <input v-model="newProduct.name" placeholder="Nombre" required />
        <input v-model="newProduct.description" placeholder="Descripción" />
        <input v-model.number="newProduct.price" type="number" step="0.01" placeholder="Precio" required />
        <input v-model="newProduct.category" placeholder="Categoría" />
        <input v-model="newProduct.image_url" placeholder="URL de imagen (/uploads/products/...)" />
        <label>
          <input type="checkbox" v-model="newProduct.is_available" />
          Disponible
        </label>
        <button type="submit" :disabled="creating">
          {{ creating ? "Guardando..." : "Crear producto" }}
        </button>
      </form>
    </section>

    <!-- CATÁLOGO / CRUD -->
    <section style="border: 1px solid #ccc; padding: 1rem;">
      <h2>3. Catálogo (Leer / Editar / Borrar)</h2>
      <button type="button" @click="fetchProducts" :disabled="loading">
        {{ loading ? "Cargando..." : "Refrescar lista" }}
      </button>

      <p v-if="loading">Cargando productos...</p>
      <p v-else-if="products.length === 0">No hay productos todavía.</p>

      <ul v-else style="list-style: none; padding: 0; display: grid; gap: 1rem; margin-top: 1rem;">
        <li
          v-for="product in products"
          :key="product.id"
          style="border: 1px solid #ddd; padding: 1rem; display: flex; gap: 1rem; align-items: flex-start;"
        >
          <img
            v-if="product.image_url"
            :src="product.image_url"
            :alt="product.name"
            style="width: 90px; height: 90px; object-fit: cover; border: 1px solid #eee;"
          />

          <div style="flex: 1;">
            <!-- MODO LECTURA -->
            <div v-if="editingId !== product.id">
              <strong>#{{ product.id }} — {{ product.name }}</strong>
              <p style="margin: 0.25rem 0;">{{ product.description }}</p>
              <small>
                Precio: {{ product.price }} | Categoría: {{ product.category }} |
                Disponible: {{ product.is_available ? "Sí" : "No" }}
              </small>
              <div style="margin-top: 0.5rem; display: flex; gap: 0.5rem;">
                <button type="button" @click="startEdit(product)">Editar</button>
                <button type="button" @click="deleteProduct(product.id)">Borrar</button>
              </div>
            </div>

            <!-- MODO EDICIÓN -->
            <form v-else @submit.prevent="saveEdit(product.id)" style="display: grid; gap: 0.4rem; max-width: 420px;">
              <input v-model="editForm.name" placeholder="Nombre" required />
              <input v-model="editForm.description" placeholder="Descripción" />
              <input v-model.number="editForm.price" type="number" step="0.01" placeholder="Precio" required />
              <input v-model="editForm.category" placeholder="Categoría" />
              <input v-model="editForm.image_url" placeholder="URL de imagen" />
              <label>
                <input type="checkbox" v-model="editForm.is_available" />
                Disponible
              </label>
              <div style="display: flex; gap: 0.5rem;">
                <button type="submit">Guardar</button>
                <button type="button" @click="cancelEdit">Cancelar</button>
              </div>
            </form>
          </div>
        </li>
      </ul>
    </section>
  </main>
</template>