"""Data models for the clothing website."""

from dataclasses import dataclass
from typing import List
from datetime import datetime


@dataclass
class Product:
    """Product data model with validation."""
    id: str
    name: str
    price: float
    original_price: float
    images: List[str]
    sizes: List[str]
    category: str
    description: str
    in_stock: bool = True
    featured: bool = False
    created_at: datetime = None
    
    def __post_init__(self):
        """Validate product data after initialization."""
        if self.created_at is None:
            self.created_at = datetime.now()
        
        # Validate ID
        if not self.id or not isinstance(self.id, str):
            raise ValueError("Product ID must be a non-empty string")
        
        # Validate name
        if not isinstance(self.name, str) or len(self.name) < 3 or len(self.name) > 100:
            raise ValueError("Product name must be between 3 and 100 characters")
        
        # Validate price
        if not isinstance(self.price, (int, float)) or self.price <= 0:
            raise ValueError("Product price must be a positive number")
        
        # Validate images
        if not isinstance(self.images, list) or len(self.images) == 0:
            raise ValueError("Product must have at least one image URL")
        
        # Validate sizes
        if not isinstance(self.sizes, list) or len(self.sizes) == 0:
            raise ValueError("Product must have at least one size option")
        
        # Validate category
        valid_categories = ["T-Shirts", "Hoodies", "Jackets", "Pants", "Accessories"]
        if self.category not in valid_categories:
            raise ValueError(f"Product category must be one of {valid_categories}")


@dataclass
class CartItem:
    """Cart item data model with validation."""
    id: str
    product_id: str
    product_name: str
    product_image: str
    size: str
    quantity: int
    price: float
    added_at: datetime = None
    
    def __post_init__(self):
        """Validate cart item data after initialization."""
        if self.added_at is None:
            self.added_at = datetime.now()
        
        # Validate quantity
        if not isinstance(self.quantity, int) or self.quantity < 1 or self.quantity > 99:
            raise ValueError("Cart item quantity must be between 1 and 99")
        
        # Validate price
        if not isinstance(self.price, (int, float)) or self.price < 0:
            raise ValueError("Cart item price must be non-negative")
        
        # Validate required fields
        if not self.id or not self.product_id or not self.product_name:
            raise ValueError("Cart item must have id, product_id, and product_name")


@dataclass
class FilterState:
    """Filter state data model."""
    selected_categories: List[str]
    selected_sizes: List[str]
    min_price: float
    max_price: float
    sort_by: str = "PRICE_LOW_TO_HIGH"
    
    def __post_init__(self):
        """Validate filter state after initialization."""
        # Validate price range
        if not isinstance(self.min_price, (int, float)) or self.min_price < 0:
            raise ValueError("Minimum price must be non-negative")
        
        if not isinstance(self.max_price, (int, float)) or self.max_price < self.min_price:
            raise ValueError("Maximum price must be greater than or equal to minimum price")
        
        # Validate sort option
        valid_sort_options = ["PRICE_LOW_TO_HIGH", "PRICE_HIGH_TO_LOW", "NEWEST_FIRST", "NAME_A_TO_Z"]
        if self.sort_by not in valid_sort_options:
            raise ValueError(f"Sort option must be one of {valid_sort_options}")
