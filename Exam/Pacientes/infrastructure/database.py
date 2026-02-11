from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime, Float, ForeignKey, Enum as SQLEnum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import enum

SQLALCHEMY_DATABASE_URL = "sqlite:///./pedidos.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


class EstadoPedidoDB(enum.Enum):
    PENDIENTE = "pendiente"
    PREPARACION = "en_preparacion"
    LISTO = "listo"
    ENTREGADO = "entregado"
    CANCELADO = "cancelado"


class ItemPedidoDB(Base):
    __tablename__ = "items_pedido"
    
    id_item = Column(Integer, primary_key=True, index=True)
    id_pedido = Column(Integer, ForeignKey("pedidos.idpedido"))
    nombre_producto = Column(String, nullable=False)
    cantidad = Column(Integer, nullable=False, default=1)
    precio_unitario = Column(Float, nullable=False)
    subtotal = Column(Float, nullable=False)


class PedidoDB(Base):
    __tablename__ = "pedidos"
    
    idpedido = Column(Integer, primary_key=True, index=True)
    idusuario = Column(Integer, nullable=False, index=True)
    fecha_pedido = Column(DateTime, default=datetime.now)
    estado = Column(SQLEnum(EstadoPedidoDB), default=EstadoPedidoDB.PENDIENTE)
    total = Column(Float, nullable=False, default=0.0)
    direccion_entrega = Column(String, nullable=False)
    
    items = relationship("ItemPedidoDB", cascade="all, delete-orphan")


Base.metadata.create_all(bind=engine)