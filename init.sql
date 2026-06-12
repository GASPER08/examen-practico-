
CREATE TABLE IF NOT EXISTS productos (
 id SERIAL PRIMARY KEY,
 nombre VARCHAR(100),
 precio NUMERIC(10,2),
 stock INTEGER
);

INSERT INTO productos(nombre,precio,stock) VALUES
('Laptop',850.00,10),
('Mouse',15.50,50),
('Teclado',25.00,40),
('Monitor',180.00,20),
('Impresora',120.00,15);
