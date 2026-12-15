# Global Database API — official interface and documentation evidence index

**Aligned provider inventory:** 76 records · 13 official documentation references recorded · 64 not yet verified.

## Interface classification policy
Database interfaces are not interchangeable. A native wire protocol (e.g. PostgreSQL, MySQL or Redis RESP) is not a cloud control-plane REST API. A control-plane API manages clusters, users, backups or network settings; a data-plane API executes queries or reads/writes data; client SDKs and drivers are separate interfaces. Every product/edition/region must be assessed separately.

| Provider | Provider ID | Official documentation | Interface class |
|---|---|---|---|
| Amazon Web Services | `aws` | [Official documentation](https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/) | `CONTROL_PLANE_REST_AND_DATA_PLANE_APIS` |
| Google Cloud | `google_cloud` | [Official documentation](https://docs.cloud.google.com/sql/docs/postgres/admin-api) | `CONTROL_PLANE_REST_AND_DATA_PLANE_APIS` |
| Microsoft Azure | `microsoft_azure` | [Official documentation](https://learn.microsoft.com/en-us/rest/api/postgresql/) | `CONTROL_PLANE_REST_APIS` |
| DigitalOcean | `digitalocean` | [Official documentation](https://docs.digitalocean.com/reference/api/reference/databases/) | `CONTROL_PLANE_REST_API` |
| MongoDB | `mongodb` | [Official documentation](https://www.mongodb.com/docs/atlas/api/atlas-admin-api-ref/) | `CONTROL_PLANE_REST_API_AND_NATIVE_WIRE_PROTOCOL` |
| PostgreSQL Global Development Group | `postgresql` | [Official documentation](https://www.postgresql.org/docs/current/protocol.html) | `NATIVE_WIRE_PROTOCOL_AND_CLIENT_LIBRARIES` |
| Oracle MySQL | `mysql` | [Official documentation](https://dev.mysql.com/doc/dev/mysql-server/latest/PAGE_PROTOCOL.html) | `NATIVE_WIRE_PROTOCOL_AND_CLIENT_LIBRARIES` |
| Redis | `redis` | [Official documentation](https://redis.io/docs/latest/develop/reference/protocol-spec/) | `NATIVE_RESP_WIRE_PROTOCOL` |
| Neo4j | `neo4j` | [Official documentation](https://neo4j.com/docs/query-api/current/) | `QUERY_API_AND_BOLT_PROTOCOL` |
| ClickHouse | `clickhouse` | [Official documentation](https://clickhouse.com/docs/interfaces/http) | `HTTP_AND_NATIVE_CLIENT_INTERFACES` |
| Firebase / Cloud Firestore | `firebase` | [Official REST API reference](https://firebase.google.com/docs/firestore/reference/rest) | `DATA_PLANE_REST_API_AND_CLIENT_SDK` |
| Snowflake | `snowflake` | [Official documentation](https://docs.snowflake.com/en/developer-guide/sql-api) | `SQL_REST_API_AND_CONTROL_PLANE_REST_APIS` |
| Supabase | `supabase` | [Official documentation](https://supabase.com/docs/guides/api) | `DATA_PLANE_REST_API` |
| Google Firebase | `firebase` | [Official documentation](https://firebase.google.com/docs/firestore/use-rest-api) | `DATA_PLANE_SDK_AND_REST_API` |

## Documentation not yet verified
`oracle`, `ibm`, `alibaba_cloud`, `tencent_cloud`, `huawei_cloud`, `ovhcloud`, `vultr`, `hetzner`, `aiven`, `mariadb`, `sqlite`, `valkey`, `apache_cassandra`, `scylladb`, `couchbase`, `couchdb`, `arangodb`, `cockroachdb`, `yugabytedb`, `tidb`, `oceanbase`, `singlestore`, `databricks`, `duckdb`, `motherduck`, `elasticsearch`, `opensearch`, `meilisearch`, `typesense`, `influxdb`, `timescaledb`, `questdb`, `milvus`, `zilliz`, `pinecone`, `weaviate`, `qdrant`, `chroma`, `neon`, `planetscale`, `convex`, `appwrite`, `xata`, `firebolt`, `starrocks`, `apache_doris`, `aerospike`, `dragonfly`, `keydb`, `crunchy_data`, `faunadb`, `firebase`, `cloudflare`, `percona`, `datastax`, `apache_hbase`, `apache_ignite`, `apache_iceberg`, `delta_lake`, `apache_pinot`, `apache_trino`, `janusgraph`, `memgraph`, `dgraph`

## API package contract
Each provider has a dedicated `<provider_id>_database_api_ecosystem` package with root `provider.json`, `README.md`, `manager.py`, `manager.php`. Each package has 8 modules: `providers`, `authentication`, `clients`, `endpoints`, `adapters`, `schemas`, `rate_limits`, `webhooks`. Every module contains `module.json`, `manager.py`, `manager.php`.

**Runtime status:** all records remain `NOT_CONFIGURED`; zero live integrations, credentials, API calls, SDK clients, endpoint adapters or webhook receivers are enabled by this inventory.
