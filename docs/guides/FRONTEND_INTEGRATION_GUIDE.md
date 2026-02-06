# Frontend Integration Guide

## Entity Card System - Works with Any Frontend

This guide shows how to use the entity API with different frontend frameworks.

---

## 📁 Files Generated

1. **data/entity_metadata.json** - Full entity database (225KB)
2. **data/entity_lookup.json** - Quick lookup (44KB)
3. **api_entities.py** - Backend API (FastAPI/Flask ready)

---

## 🚀 React Example

### 1. Entity Card Component

```jsx
// components/EntityCard.jsx
import React from 'react';

const EntityCard = ({ entity }) => {
  return (
    <div className="entity-card">
      {entity.primary_image && (
        <div className="card-image">
          <img 
            src={`https://www.healthbizhub.com${entity.primary_image}`}
            alt={entity.name}
            onError={(e) => e.target.src = '/placeholder-logo.png'}
          />
        </div>
      )}
      
      <div className="card-content">
        <span className="card-category">{entity.category}</span>
        <h3 className="card-title">{entity.name}</h3>
        <p className="card-description">
          {entity.description.substring(0, 150)}...
        </p>
      </div>
      
      <div className="card-footer">
        <a 
          href={entity.url} 
          target="_blank" 
          rel="noopener noreferrer"
          className="card-link"
        >
          Learn More →
        </a>
      </div>
    </div>
  );
};

export default EntityCard;
```

### 2. Fetch Entities

```jsx
// hooks/useEntities.js
import { useState, useEffect } from 'react';

export const useEntities = () => {
  const [entities, setEntities] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('/api/entities')
      .then(res => res.json())
      .then(data => {
        setEntities(Object.values(data.data));
        setLoading(false);
      });
  }, []);

  return { entities, loading };
};
```

### 3. Display Cards

```jsx
// pages/EntitiesPage.jsx
import React from 'react';
import { useEntities } from '../hooks/useEntities';
import EntityCard from '../components/EntityCard';

const EntitiesPage = () => {
  const { entities, loading } = useEntities();

  if (loading) return <div>Loading...</div>;

  return (
    <div className="entities-grid">
      {entities.map(entity => (
        <EntityCard key={entity.id} entity={entity} />
      ))}
    </div>
  );
};

export default EntitiesPage;
```

### 4. CSS (Google Maps Style)

```css
/* styles/EntityCard.css */
.entity-card {
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  overflow: hidden;
  transition: transform 0.2s, box-shadow 0.2s;
  cursor: pointer;
}

.entity-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 4px 16px rgba(0,0,0,0.15);
}

.card-image {
  height: 160px;
  background: #f5f5f5;
  display: flex;
  align-items: center;
  justify-content: center;
}

.card-image img {
  max-width: 80%;
  max-height: 120px;
  object-fit: contain;
}

.card-content {
  padding: 16px;
}

.card-category {
  display: inline-block;
  padding: 4px 12px;
  background: #e3f2fd;
  color: #1976d2;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 600;
  text-transform: uppercase;
  margin-bottom: 8px;
}

.card-title {
  font-size: 18px;
  font-weight: 600;
  margin: 8px 0;
  color: #333;
}

.card-description {
  font-size: 14px;
  color: #666;
  line-height: 1.5;
  margin: 8px 0;
}

.card-footer {
  padding: 12px 16px;
  border-top: 1px solid #eee;
}

.card-link {
  color: #1976d2;
  text-decoration: none;
  font-weight: 600;
  font-size: 14px;
  display: inline-flex;
  align-items: center;
  gap: 4px;
}

.card-link:hover {
  color: #1565c0;
}

.entities-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 24px;
  padding: 24px;
}
```

---

## 🟢 Vue.js Example

```vue
<!-- components/EntityCard.vue -->
<template>
  <div class="entity-card" @click="openLink">
    <div v-if="entity.primary_image" class="card-image">
      <img 
        :src="`https://www.healthbizhub.com${entity.primary_image}`"
        :alt="entity.name"
        @error="handleImageError"
      />
    </div>
    
    <div class="card-content">
      <span class="card-category">{{ entity.category }}</span>
      <h3 class="card-title">{{ entity.name }}</h3>
      <p class="card-description">
        {{ entity.description.substring(0, 150) }}...
      </p>
    </div>
    
    <div class="card-footer">
      <a :href="entity.url" target="_blank" class="card-link">
        Learn More →
      </a>
    </div>
  </div>
</template>

<script>
export default {
  name: 'EntityCard',
  props: {
    entity: {
      type: Object,
      required: true
    }
  },
  methods: {
    openLink() {
      window.open(this.entity.url, '_blank');
    },
    handleImageError(e) {
      e.target.src = '/placeholder-logo.png';
    }
  }
}
</script>
```

---

## ⚡ Next.js Example

```tsx
// app/entities/page.tsx
import { EntityCard } from '@/components/EntityCard';

async function getEntities() {
  const res = await fetch('http://localhost:8000/api/entities', {
    cache: 'no-store'
  });
  const data = await res.json();
  return Object.values(data.data);
}

export default async function EntitiesPage() {
  const entities = await getEntities();

  return (
    <div className="entities-grid">
      {entities.map((entity: any) => (
        <EntityCard key={entity.id} entity={entity} />
      ))}
    </div>
  );
}
```

---

## 🔌 API Integration Options

### Option 1: FastAPI Backend (Recommended)

```bash
# Install FastAPI
pip install fastapi uvicorn python-multipart

# Create api_server.py
```

```python
# api_server.py
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from api_entities import EntityAPI

app = FastAPI(title="HealthBizHub API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api = EntityAPI()

@app.get("/api/entities")
def get_entities():
    return api.get_all_entities()

@app.get("/api/entities/{entity_id}")
def get_entity(entity_id: str):
    return api.get_entity_by_id(entity_id)

@app.get("/api/cards/{entity_id}")
def get_card(entity_id: str):
    return api.get_entity_card(entity_id)

@app.get("/api/entities/search")
def search(q: str = Query(...)):
    return api.search_entities(q)
```

```bash
# Run server
uvicorn api_server:app --reload --port 8000
```

### Option 2: Direct JSON Loading (Static)

```jsx
// Load JSON directly in frontend (no backend needed)
import entityData from './data/entity_metadata.json';

const entities = Object.values(entityData.entities);
```

### Option 3: Next.js API Routes

```typescript
// app/api/entities/route.ts
import { NextResponse } from 'next/server';
import entityData from '@/data/entity_metadata.json';

export async function GET() {
  return NextResponse.json({
    success: true,
    data: entityData.entities,
    total: entityData.total_count
  });
}
```

---

## 📱 Mobile-Responsive Grid

```css
/* Responsive grid for all screen sizes */
.entities-grid {
  display: grid;
  gap: 20px;
  padding: 20px;
}

/* Mobile: 1 column */
@media (max-width: 640px) {
  .entities-grid {
    grid-template-columns: 1fr;
  }
}

/* Tablet: 2 columns */
@media (min-width: 641px) and (max-width: 1024px) {
  .entities-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

/* Desktop: 3+ columns */
@media (min-width: 1025px) {
  .entities-grid {
    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  }
}
```

---

## 🎨 Chatbot Integration

### Show cards in chatbot responses:

```jsx
// components/ChatMessage.jsx
const ChatMessage = ({ message }) => {
  const { text, entities } = message;
  
  return (
    <div className="chat-message">
      <p>{text}</p>
      
      {entities && entities.length > 0 && (
        <div className="chat-cards">
          {entities.map(entity => (
            <EntityCard key={entity.id} entity={entity} compact />
          ))}
        </div>
      )}
    </div>
  );
};
```

---

## ✅ Summary

**Backend Ready:**
- ✅ 197 entities extracted
- ✅ JSON database (frontend-compatible)
- ✅ REST API endpoints ready
- ✅ FastAPI/Flask examples included

**Frontend Ready:**
- ✅ React components
- ✅ Vue components  
- ✅ Next.js examples
- ✅ Google Maps-style CSS
- ✅ Mobile responsive

**Next Steps:**
1. Choose your frontend framework
2. Set up API backend (FastAPI recommended)
3. Copy component code
4. Style with provided CSS
5. Done! 🎉
