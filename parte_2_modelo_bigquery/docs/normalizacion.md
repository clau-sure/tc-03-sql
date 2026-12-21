# Nexo Tech · Decisiones de diseño

Nexo Tech vende electrónica en varios países europeos. Todos los importes están en euros.

![Modelo de ventas](er_diagram.png)

## Pedidos y productos

Un pedido puede incluir varios productos y cada producto puede aparecer en distintos pedidos. He resuelto esta relación N:M con `order_items`. Si se compran dos unidades del mismo teclado, guardo una línea con cantidad 2. La clave compuesta por pedido y producto impide repetir esa línea.

En el catálogo guardo el precio y el coste actuales. En cada línea conservo los valores vigentes en la compra para que una actualización del catálogo no cambie el margen histórico. El descuento se expresa en euros por unidad. El importe de la línea es la cantidad multiplicada por la diferencia entre precio unitario y descuento.

## Pagos y valoraciones

He supuesto un único intento de pago por pedido, sin pagos parciales. El importe es el que se intentó cobrar, incluso si el pago falló. Para calcular ventas solo cuento pagos completados. Un reembolso es total.

Una línea admite como máximo una valoración. Su clave identifica también la línea comprada y permite recuperar al cliente a través del pedido. Solo genero opiniones de pedidos entregados.

## Normalización

- **1FN.** Cada campo contiene un solo valor. Los productos de un pedido se guardan en filas independientes y la dirección de entrega se separa en calle, código postal, ciudad y país.
- **2FN.** En `order_items`, cantidad, precio, coste y descuento corresponden a la combinación de pedido y producto. En `reviews`, la puntuación y el comentario corresponden a esa compra concreta. El resto de tablas tiene una clave simple.
- **3FN.** La descripción de una categoría se guarda en `categories` y el canal de captación en `customers`. La dirección del pedido registra el destino elegido en esa compra, que puede diferir del domicilio actual. El total se calcula a partir de las líneas y se contrasta con el importe registrado en el pago.
