# Global Database CORE — official provider and technology directory

**Canonical inventory:** 76 curated providers/projects/platforms · 16 database capability categories.

This directory deliberately separates database engines and open-source projects from managed database vendors, cloud providers and database-as-a-service platforms. A provider entry does not imply that every named product has an API or that every regional edition is available.

| Provider ID | Official provider / project | Provider type | Technology family | Representative database products / technologies |
|---|---|---|---|---|
| `aws` | Amazon Web Services | `cloud_database_provider` | `multi_model` | Amazon RDS;Aurora;DynamoDB;DocumentDB;Neptune;Keyspaces;Timestream;Redshift |
| `google_cloud` | Google Cloud | `cloud_database_provider` | `multi_model` | Cloud SQL;AlloyDB;Spanner;Firestore;Bigtable;BigQuery;Memorystore |
| `microsoft_azure` | Microsoft Azure | `cloud_database_provider` | `multi_model` | Azure SQL;Azure Database for PostgreSQL;Azure Database for MySQL;Cosmos DB;Azure Managed Redis |
| `oracle` | Oracle | `database_vendor` | `relational_and_multimodel` | Oracle AI Database;Autonomous Database;MySQL HeatWave;NoSQL Database |
| `ibm` | IBM | `cloud_database_provider` | `multi_model` | Db2;Cloud Databases for PostgreSQL;Cloud Databases for MongoDB;Cloud Databases for Redis |
| `alibaba_cloud` | Alibaba Cloud | `cloud_database_provider` | `multi_model` | ApsaraDB RDS;PolarDB;Lindorm;Tair;AnalyticDB |
| `tencent_cloud` | Tencent Cloud | `cloud_database_provider` | `multi_model` | TencentDB for MySQL;PostgreSQL;MongoDB;Redis;TDSQL |
| `huawei_cloud` | Huawei Cloud | `cloud_database_provider` | `multi_model` | GaussDB;RDS;DDS;GeminiDB;DCS |
| `digitalocean` | DigitalOcean | `managed_database_provider` | `multi_model` | Managed PostgreSQL;MySQL;MongoDB;Valkey;Caching;OpenSearch |
| `ovhcloud` | OVHcloud | `managed_database_provider` | `multi_model` | Managed PostgreSQL;MySQL;MongoDB;Redis;Kafka |
| `vultr` | Vultr | `managed_database_provider` | `relational_and_key_value` | Managed PostgreSQL;MySQL;Valkey |
| `hetzner` | Hetzner | `cloud_infrastructure_provider` | `database_hosting` | Cloud servers and storage for self-managed databases |
| `aiven` | Aiven | `managed_database_provider` | `multi_model` | PostgreSQL;MySQL;OpenSearch;Kafka;ClickHouse;Valkey |
| `mongodb` | MongoDB | `database_vendor` | `document_and_vector` | MongoDB Server;MongoDB Atlas;Atlas Vector Search |
| `postgresql` | PostgreSQL Global Development Group | `database_project` | `relational_sql` | PostgreSQL;libpq;logical replication;extensions |
| `mysql` | Oracle MySQL | `database_project` | `relational_sql` | MySQL Server;MySQL Router;Connectors;Group Replication |
| `mariadb` | MariaDB Foundation and Corporation | `database_project` | `relational_sql` | MariaDB Server;MaxScale;Connectors |
| `sqlite` | SQLite Consortium | `database_project` | `embedded_relational` | SQLite;SQLite extensions;SQLite C API |
| `redis` | Redis | `database_project` | `key_value_cache` | Redis Open Source;Redis Stack;Redis Enterprise |
| `valkey` | Valkey Project | `database_project` | `key_value_cache` | Valkey;Valkey GLIDE |
| `apache_cassandra` | Apache Software Foundation | `database_project` | `wide_column` | Apache Cassandra;CQL;Native Protocol |
| `scylladb` | ScyllaDB | `database_vendor` | `wide_column` | ScyllaDB;Alternator;CQL;Scylla Cloud |
| `couchbase` | Couchbase | `database_vendor` | `document_key_value` | Couchbase Server;Capella;SQL++;Analytics;Search |
| `couchdb` | Apache CouchDB | `database_project` | `document` | Apache CouchDB;HTTP API;Replication |
| `arangodb` | ArangoDB | `database_vendor` | `multi_model_graph_document` | ArangoDB;ArangoGraph |
| `neo4j` | Neo4j | `database_vendor` | `graph` | Neo4j Graph Database;Aura;Cypher |
| `cockroachdb` | Cockroach Labs | `database_vendor` | `distributed_sql` | CockroachDB;CockroachDB Cloud |
| `yugabytedb` | Yugabyte | `database_vendor` | `distributed_sql` | YugabyteDB;YugabyteDB Aeon;YSQL;YCQL |
| `tidb` | PingCAP | `database_vendor` | `distributed_sql` | TiDB;TiDB Cloud;TiKV;TiFlash |
| `oceanbase` | OceanBase | `database_vendor` | `distributed_sql` | OceanBase Database;OceanBase Cloud |
| `singlestore` | SingleStore | `database_vendor` | `distributed_sql_analytics` | SingleStoreDB;Managed Service |
| `clickhouse` | ClickHouse | `database_vendor` | `columnar_analytics` | ClickHouse;ClickHouse Cloud |
| `snowflake` | Snowflake | `cloud_data_platform` | `warehouse_lakehouse` | Snowflake Data Cloud;Snowflake SQL API;Snowpark |
| `databricks` | Databricks | `lakehouse_platform` | `lakehouse_analytics` | Lakehouse;Delta Lake;Unity Catalog;SQL Warehouses |
| `duckdb` | DuckDB Foundation | `database_project` | `embedded_analytics` | DuckDB;DuckDB extensions;DuckDB clients |
| `motherduck` | MotherDuck | `managed_database_platform` | `serverless_analytics` | MotherDuck;DuckDB cloud |
| `elasticsearch` | Elastic | `database_vendor` | `search_analytics` | Elasticsearch;Elastic Cloud;Search;Vector Search |
| `opensearch` | OpenSearch Project | `database_project` | `search_analytics` | OpenSearch;OpenSearch Dashboards;Vector Search |
| `meilisearch` | Meilisearch | `database_vendor` | `search` | Meilisearch;Meilisearch Cloud |
| `typesense` | Typesense | `database_vendor` | `search` | Typesense Server;Typesense Cloud |
| `influxdb` | InfluxData | `database_vendor` | `time_series` | InfluxDB;InfluxDB Cloud;InfluxDB 3 |
| `timescaledb` | Timescale | `database_vendor` | `time_series_relational` | TimescaleDB;Tiger Cloud |
| `questdb` | QuestDB | `database_vendor` | `time_series` | QuestDB;QuestDB Cloud;ILP;PostgreSQL wire protocol |
| `milvus` | LF AI & Data Foundation | `database_project` | `vector` | Milvus;Milvus Lite |
| `zilliz` | Zilliz | `managed_vector_database_provider` | `vector` | Zilliz Cloud;Milvus |
| `pinecone` | Pinecone Systems | `managed_vector_database_provider` | `vector` | Pinecone Vector Database;Inference |
| `weaviate` | Weaviate | `database_vendor` | `vector` | Weaviate Database;Weaviate Cloud |
| `qdrant` | Qdrant | `database_vendor` | `vector` | Qdrant;Qdrant Cloud |
| `chroma` | Chroma | `database_project` | `vector` | ChromaDB;Chroma Cloud |
| `supabase` | Supabase | `backend_as_a_service` | `postgresql_platform` | Supabase Database;Data REST API;Realtime;Edge Functions |
| `neon` | Neon | `managed_database_platform` | `serverless_postgresql` | Neon Serverless Postgres;Branching |
| `planetscale` | PlanetScale | `managed_database_platform` | `serverless_mysql_postgresql` | PlanetScale Vitess;PlanetScale Postgres |
| `convex` | Convex | `backend_as_a_service` | `document_reactive_database` | Convex Database;Functions;Reactive Queries |
| `appwrite` | Appwrite | `backend_as_a_service` | `document_database` | Appwrite Databases;TablesDB;Cloud |
| `xata` | Xata | `managed_database_platform` | `postgresql_search` | Xata;PostgreSQL;Search |
| `firebolt` | Firebolt | `cloud_data_warehouse` | `analytics_warehouse` | Firebolt Cloud;SQL Engine |
| `starrocks` | StarRocks | `database_project` | `analytics_warehouse` | StarRocks;Shared-data architecture |
| `apache_doris` | Apache Software Foundation | `database_project` | `analytics_warehouse` | Apache Doris;MySQL protocol |
| `aerospike` | Aerospike | `database_vendor` | `key_value_wide_column` | Aerospike Database;Aerospike Cloud |
| `dragonfly` | DragonflyDB | `database_vendor` | `key_value_cache` | Dragonfly;Dragonfly Cloud |
| `keydb` | KeyDB | `database_project` | `key_value_cache` | KeyDB;Active-replica Redis-compatible database |
| `crunchy_data` | Crunchy Data | `database_vendor` | `postgresql_platform` | Crunchy Postgres;Crunchy Bridge |
| `faunadb` | Fauna | `database_vendor` | `document_distributed` | Fauna Database;FQL |
| `firebase` | Google Firebase | `backend_as_a_service` | `document_realtime` | Cloud Firestore;Realtime Database |
| `cloudflare` | Cloudflare | `cloud_database_provider` | `sqlite_edge` | D1;Durable Objects SQLite;Hyperdrive |
| `percona` | Percona | `database_vendor` | `database_distribution` | Percona Server for MySQL;PostgreSQL;MongoDB;Monitoring |
| `datastax` | DataStax | `database_vendor` | `wide_column_vector` | Astra DB;Cassandra;Astra Streaming |
| `apache_hbase` | Apache Software Foundation | `database_project` | `wide_column` | Apache HBase;REST Gateway;Thrift |
| `apache_ignite` | Apache Software Foundation | `database_project` | `distributed_sql_key_value` | Apache Ignite;SQL;Key-value |
| `apache_iceberg` | Apache Software Foundation | `table_format_project` | `lakehouse_table_format` | Apache Iceberg;REST Catalog specification |
| `delta_lake` | Linux Foundation Delta Lake | `table_format_project` | `lakehouse_table_format` | Delta Lake;Delta Sharing |
| `apache_pinot` | Apache Software Foundation | `database_project` | `real_time_analytics` | Apache Pinot;Broker APIs |
| `apache_trino` | Trino Software Foundation | `database_project` | `distributed_sql_query` | Trino;SQL;Connectors |
| `janusgraph` | JanusGraph | `database_project` | `graph` | JanusGraph;Gremlin |
| `memgraph` | Memgraph | `database_vendor` | `graph` | Memgraph;Cypher;Memgraph Cloud |
| `dgraph` | Dgraph Labs | `database_vendor` | `graph` | Dgraph;GraphQL;DQL |

## CORE package contract
Each provider has a dedicated `<provider_id>_database_core_ecosystem` package with root `provider.json`, `README.md`, `manager.py`, `manager.php`. Each package has 10 modules: `authentication`, `capabilities`, `docs`, `events`, `lifecycle`, `models`, `schemas`, `security`, `services`, `tests`. Every module contains `module.json`, `manager.py`, `manager.php`.

## Architecture boundary
CORE owns provider-neutral taxonomy, capability models, product/domain mapping, lifecycle metadata, schemas, security and governance contracts. Live drivers, credentials, query execution, migrations, provisioning, backups and data mutation remain disabled in this metadata inventory.
