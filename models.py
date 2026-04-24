from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class Categoria(Base):
    __tablename__ = "categorias"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(50), nullable=False, unique=True)
    descricao = Column(String(200))
    
    pizzas = relationship("Pizza", back_populates="categoria")


class Pizza(Base):
    __tablename__ = "pizzas"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    descricao = Column(Text)
    preco = Column(Float, nullable=False)
    imagem_url = Column(String(255))
    disponivel = Column(Boolean, default=True)
    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    categoria = relationship("Categoria", back_populates="pizzas")
    itens_pedido = relationship("ItemPedido", back_populates="pizza")


class Cliente(Base):
    __tablename__ = "clientes"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    telefone = Column(String(20))
    email = Column(String(100))
    endereco = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    pedidos = relationship("Pedido", back_populates="cliente")


class Pedido(Base):
    __tablename__ = "pedidos"
    
    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    status = Column(String(20), default="pendente")  # pendente, preparando, pronto, entregue
    total = Column(Float, default=0.0)
    observacoes = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    cliente = relationship("Cliente", back_populates="pedidos")
    itens = relationship("ItemPedido", back_populates="pedido")


class ItemPedido(Base):
    __tablename__ = "itens_pedido"
    
    id = Column(Integer, primary_key=True, index=True)
    pedido_id = Column(Integer, ForeignKey("pedidos.id"))
    pizza_id = Column(Integer, ForeignKey("pizzas.id"))
    quantidade = Column(Integer, default=1)
    preco_unitario = Column(Float, nullable=False)
    
    pedido = relationship("Pedido", back_populates="itens")
    pizza = relationship("Pizza", back_populates="itens_pedido")
