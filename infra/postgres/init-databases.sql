CREATE USER auth_user WITH PASSWORD 'auth_pass_secret';
CREATE USER catalog_user WITH PASSWORD 'catalog_pass_secret';
CREATE USER order_user WITH PASSWORD 'order_pass_secret';
CREATE USER shipping_user WITH PASSWORD 'shipping_pass_secret';
CREATE USER payment_user WITH PASSWORD 'payment_pass_secret';

CREATE DATABASE auth_db OWNER auth_user;
CREATE DATABASE catalog_db OWNER catalog_user;
CREATE DATABASE order_db OWNER order_user;
CREATE DATABASE shipping_db OWNER shipping_user;
CREATE DATABASE payment_db OWNER payment_user;

REVOKE ALL ON DATABASE auth_db FROM PUBLIC;
REVOKE ALL ON DATABASE catalog_db FROM PUBLIC;
REVOKE ALL ON DATABASE order_db FROM PUBLIC;
REVOKE ALL ON DATABASE shipping_db FROM PUBLIC;
REVOKE ALL ON DATABASE payment_db FROM PUBLIC;

GRANT ALL PRIVILEGES ON DATABASE auth_db TO auth_user;
GRANT ALL PRIVILEGES ON DATABASE catalog_db TO catalog_user;
GRANT ALL PRIVILEGES ON DATABASE order_db TO order_user;
GRANT ALL PRIVILEGES ON DATABASE shipping_db TO shipping_user;
GRANT ALL PRIVILEGES ON DATABASE payment_db TO payment_user;

\connect auth_db
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT ALL ON SCHEMA public TO auth_user;

\connect catalog_db
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT ALL ON SCHEMA public TO catalog_user;

\connect order_db
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT ALL ON SCHEMA public TO order_user;

\connect shipping_db
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT ALL ON SCHEMA public TO shipping_user;

\connect payment_db
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT ALL ON SCHEMA public TO payment_user;
