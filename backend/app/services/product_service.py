from sqlalchemy.orm import Session

from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate


def create_product(db: Session, product_in: ProductCreate) -> Product:
    product = Product(**product_in.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def get_products(db: Session, only_available: bool = False) -> list[Product]:
    query = db.query(Product)
    if only_available:
        query = query.filter(Product.is_available.is_(True))
    return query.order_by(Product.id.desc()).all()


def get_product_by_id(db: Session, product_id: int) -> Product | None:
    return db.query(Product).filter(Product.id == product_id).first()


def update_product(db: Session, product_id: int, product_in: ProductUpdate) -> Product | None:
    product = get_product_by_id(db, product_id)
    if product is None:
        return None

    update_data = product_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(product, field, value)

    db.commit()
    db.refresh(product)
    return product


def delete_product(db: Session, product_id: int) -> Product | None:
    product = get_product_by_id(db, product_id)
    if product is None:
        return None

    db.delete(product)
    db.commit()
    return product