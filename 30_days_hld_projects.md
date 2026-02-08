# 30 Days, 30 Projects: Mastering High-Level Design Concepts

## Introduction

This 30-day challenge is designed to help you understand and implement fundamental high-level design concepts through hands-on projects. Each project focuses on a specific architectural pattern or design principle, progressing from foundational concepts to more complex distributed systems.

By the end of this journey, you'll have built 30 working projects and gained deep insights into scalable system design, making you better prepared for technical interviews and real-world engineering challenges.

---

## Week 1: Foundational Design Patterns (Days 1-7)

### Day 1: URL Shortener (Python + Flask)
**High-Level Design Concept: Hash-based System Design**

Build a URL shortening service like bit.ly to understand hash functions, collision handling, and scalable ID generation.

**Key Concepts:**
- Base62 encoding for short URL generation
- Hash collision resolution strategies
- Database schema design for key-value storage
- Redirect mechanisms (301 vs 302)

**Architecture:**
```
Client → API Server → Hash Generator → Database (URL mappings)
                   ↓
              Cache Layer (Redis)
```

**Implementation Highlights:**
- Use MD5/SHA256 for generating unique hashes
- Implement counter-based approach for guaranteed uniqueness
- Add Redis caching for frequently accessed URLs
- Design RESTful APIs: POST /shorten, GET /{shortUrl}

---

### Day 2: Rate Limiter (JavaScript/Node.js)
**High-Level Design Concept: Traffic Control & Algorithm Design**

Implement different rate limiting algorithms to protect APIs from abuse and ensure fair resource allocation.

**Key Concepts:**
- Token Bucket Algorithm
- Leaky Bucket Algorithm
- Fixed Window Counter
- Sliding Window Log

**Architecture:**
```
Client Request → Rate Limiter Middleware → Application Logic
                        ↓
                  Redis (Token Store)
```

**Implementation Highlights:**
- Compare token bucket vs sliding window approaches
- Use Redis for distributed rate limiting
- Implement per-user and per-IP limiting
- Return appropriate HTTP 429 (Too Many Requests) responses

---

### Day 3: Load Balancer Simulator (Python)
**High-Level Design Concept: Load Distribution Strategies**

Build a load balancer simulator to understand traffic distribution across multiple servers.

**Key Concepts:**
- Round Robin algorithm
- Least Connections
- Weighted Round Robin
- Consistent Hashing
- Health checks and server monitoring

**Architecture:**
```
Client → Load Balancer → [Server 1, Server 2, Server 3, ...]
              ↓
        Health Checker
```

**Implementation Highlights:**
- Simulate multiple backend servers with varying capacities
- Implement health check mechanisms
- Add metrics: response time, active connections
- Visualize load distribution with simple CLI output

---

### Day 4: In-Memory Cache (JavaScript)
**High-Level Design Concept: Caching Strategies**

Create an in-memory cache with multiple eviction policies to understand caching fundamentals.

**Key Concepts:**
- LRU (Least Recently Used)
- LFU (Least Frequently Used)
- FIFO (First In First Out)
- TTL (Time To Live)
- Cache invalidation strategies

**Architecture:**
```
Application → Cache Layer → Data Store
         ↑         ↓
         └─ Cache Miss ─┘
```

**Implementation Highlights:**
- Use Map and doubly linked list for O(1) LRU operations
- Implement TTL with setTimeout/setInterval
- Add cache statistics: hit rate, miss rate
- Create cache warming strategies

---

### Day 5: Pub/Sub System (Python)
**High-Level Design Concept: Message Queue Architecture**

Build a publish-subscribe messaging system to understand asynchronous communication patterns.

**Key Concepts:**
- Topic-based routing
- Message broker architecture
- Producer-consumer pattern
- Asynchronous processing
- Message persistence

**Architecture:**
```
Publishers → Message Broker (Topics) → Subscribers
                    ↓
              Message Queue
```

**Implementation Highlights:**
- Support multiple topics and subscribers
- Implement message filtering
- Add acknowledgment mechanisms
- Handle subscriber failures gracefully

---

### Day 6: API Gateway (Node.js/Express)
**High-Level Design Concept: Microservices Gateway Pattern**

Create an API gateway that routes requests to different backend services.

**Key Concepts:**
- Request routing and composition
- Authentication/Authorization
- Rate limiting at gateway level
- Response transformation
- Service discovery

**Architecture:**
```
Client → API Gateway → [Auth Service, User Service, Order Service, ...]
            ↓
      [Rate Limiter, Logger, Auth Middleware]
```

**Implementation Highlights:**
- Route requests based on URL patterns
- Implement JWT authentication middleware
- Add request/response logging
- Aggregate responses from multiple services

---

### Day 7: Distributed ID Generator (Python)
**High-Level Design Concept: Snowflake Algorithm**

Implement a Twitter Snowflake-like ID generator for distributed systems.

**Key Concepts:**
- Timestamp-based ID generation
- Machine ID for distributed environments
- Sequence numbers for same-millisecond requests
- 64-bit ID structure: [timestamp|machine_id|sequence]

**Architecture:**
```
Multiple ID Generator Nodes (each with unique machine_id)
         ↓
    Unique 64-bit IDs
```

**Implementation Highlights:**
- Bit manipulation for ID composition
- Handle clock drift scenarios
- Ensure monotonically increasing IDs
- Support high throughput (millions of IDs/second)

---

## Week 2: Data & Storage Systems (Days 8-14)

### Day 8: Key-Value Store (JavaScript)
**High-Level Design Concept: NoSQL Database Fundamentals**

Build a simple persistent key-value store to understand database internals.

**Key Concepts:**
- Write-Ahead Log (WAL)
- Memtable and SSTable
- Compaction strategies
- Index structures (B-tree basics)

**Architecture:**
```
Write → WAL → Memtable → SSTable (disk)
Read → Memtable → SSTable → Not Found
```

**Implementation Highlights:**
- Implement append-only log for durability
- Flush memtable to disk when size threshold reached
- Add simple compaction to merge SSTables
- Support GET, PUT, DELETE operations

---

### Day 9: Search Autocomplete (React + Python)
**High-Level Design Concept: Trie Data Structure & Prefix Search**

Create a search autocomplete feature like Google's search suggestions.

**Key Concepts:**
- Trie (prefix tree) for efficient prefix matching
- Ranking algorithms (popularity, recency)
- Caching frequent searches
- Debouncing API calls

**Architecture:**
```
User Input → Debounced Request → Trie Search → Ranked Results
                                      ↓
                                  Cache Layer
```

**Implementation Highlights:**
- Build trie from dictionary of words
- Implement prefix search with O(k) time complexity
- Add frequency/popularity scores
- React frontend with debounced input handling

---

### Day 10: File Storage System (Python)
**High-Level Design Concept: Distributed File Storage**

Design a simplified version of Dropbox/Google Drive focusing on chunking and metadata management.

**Key Concepts:**
- File chunking for efficient uploads
- Metadata storage (file info, versions)
- Deduplication using content hashing
- Synchronization basics

**Architecture:**
```
Client → API Server → Chunk Handler → Storage (S3-like)
                   ↓
            Metadata DB (file info, chunks)
```

**Implementation Highlights:**
- Split files into fixed-size chunks (4MB)
- Calculate SHA-256 for deduplication
- Store chunk metadata in database
- Simulate parallel chunk uploads

---

### Day 11: Consistent Hashing Implementation (JavaScript)
**High-Level Design Concept: Data Partitioning & Sharding**

Implement consistent hashing for distributed caching and database sharding.

**Key Concepts:**
- Hash ring architecture
- Virtual nodes for better distribution
- Minimal key redistribution on node changes
- Replication factor

**Architecture:**
```
Keys → Hash Function → Position on Ring → Assigned Node
                              ↓
                      [Node 1, Node 2, Node 3, ...]
```

**Implementation Highlights:**
- Create circular hash space (0 to 2^32-1)
- Add virtual nodes (vnodes) for each physical node
- Implement key lookup using binary search
- Visualize key distribution across nodes

---

### Day 12: Log Aggregator (Python)
**High-Level Design Concept: Distributed Logging System**

Build a centralized logging system to collect logs from multiple services.

**Key Concepts:**
- Log collection pipeline
- Structured logging (JSON format)
- Log levels and filtering
- Time-series data storage

**Architecture:**
```
[Service 1, Service 2, ...] → Log Collector → Buffer → Storage
                                                  ↓
                                            Query Interface
```

**Implementation Highlights:**
- Accept logs via HTTP POST endpoints
- Buffer logs in memory before batch writing
- Store logs in time-partitioned files
- Implement simple query by time range and level

---

### Day 13: Task Scheduler (Node.js)
**High-Level Design Concept: Job Queue & Scheduling**

Create a task scheduling system for delayed and recurring jobs.

**Key Concepts:**
- Priority queue for task ordering
- Cron-like scheduling
- Task persistence
- Worker pool pattern

**Architecture:**
```
Task Submitter → Task Queue (Priority) → Worker Pool → Execution
                      ↓
              Persistent Storage
```

**Implementation Highlights:**
- Use min-heap for next-task-to-execute selection
- Parse cron expressions for recurring tasks
- Implement worker pool for parallel execution
- Handle task failures and retries

---

### Day 14: Database Connection Pool (Python)
**High-Level Design Concept: Resource Pooling**

Implement a connection pool manager to understand resource optimization.

**Key Concepts:**
- Connection reuse
- Pool size management (min, max)
- Connection lifecycle (creation, validation, disposal)
- Timeout and wait queue

**Architecture:**
```
Application Threads → Pool Manager → [Connection 1, Connection 2, ...]
                           ↓
                     Database Server
```

**Implementation Highlights:**
- Queue for waiting requests when pool is full
- Connection health checks before reuse
- Implement acquire() and release() methods
- Add configurable timeouts and max wait time

---

## Week 3: Real-Time & Communication Systems (Days 15-21)

### Day 15: WebSocket Chat Server (Node.js)
**High-Level Design Concept: Real-Time Bidirectional Communication**

Build a real-time chat application to understand WebSocket architecture.

**Key Concepts:**
- WebSocket protocol vs HTTP
- Connection management
- Room/channel concept
- Message broadcasting

**Architecture:**
```
Clients (WebSocket) → Chat Server → Message Broker → Clients
                           ↓
                    Room Management
```

**Implementation Highlights:**
- Handle WebSocket connections with ws library
- Implement rooms for group chats
- Broadcast messages to room members
- Handle disconnections gracefully

---

### Day 16: Notification Service (Python + React)
**High-Level Design Concept: Multi-Channel Notification System**

Create a notification system supporting multiple delivery channels.

**Key Concepts:**
- Fan-out architecture
- Priority queues for notifications
- Template management
- Delivery status tracking

**Architecture:**
```
Event Trigger → Notification Service → [Email, SMS, Push, In-App]
                      ↓
            Template Engine + Queue
```

**Implementation Highlights:**
- Support multiple notification types
- Use templates for message formatting
- Implement priority-based delivery
- Track delivery status (sent, failed, pending)

---

### Day 17: Live Polling System (JavaScript + HTML)
**High-Level Design Concept: Real-Time Voting & Aggregation**

Build a live polling application like Slido or Mentimeter.

**Key Concepts:**
- Real-time vote aggregation
- Race condition handling
- Live result updates
- Anonymous vs authenticated voting

**Architecture:**
```
Voters → Voting API → Vote Aggregator → Results (WebSocket)
              ↓
        Vote Storage + Deduplication
```

**Implementation Highlights:**
- Use atomic operations for vote counting
- Implement deduplication (by IP or user ID)
- Broadcast live results via WebSocket
- Create real-time chart visualization

---

### Day 18: Event Sourcing System (Python)
**High-Level Design Concept: Event-Driven Architecture**

Implement an event sourcing pattern to understand immutable event logs.

**Key Concepts:**
- Event store (append-only log)
- Event replay for state reconstruction
- Snapshots for performance
- CQRS pattern basics

**Architecture:**
```
Commands → Event Store (append-only) → Event Handlers
               ↓                            ↓
          Event Log              State Projection/Views
```

**Implementation Highlights:**
- Store all state changes as events
- Rebuild current state by replaying events
- Implement snapshot mechanism
- Create read models from events

---

### Day 19: Webhook Delivery System (Node.js)
**High-Level Design Concept: Reliable Message Delivery**

Build a webhook delivery system with retry logic and failure handling.

**Key Concepts:**
- Exponential backoff retry strategy
- Dead letter queue
- Idempotency
- Webhook signature verification

**Architecture:**
```
Event → Webhook Manager → HTTP POST → Subscriber Endpoint
            ↓                 ↓
    Retry Queue        Success/Failure Tracking
```

**Implementation Highlights:**
- Implement exponential backoff (1s, 2s, 4s, 8s...)
- Move to dead letter queue after max retries
- Sign webhooks with HMAC for security
- Track delivery statistics

---

### Day 20: Feed Aggregator (React + Python)
**High-Level Design Concept: Content Aggregation & Ranking**

Create a social media feed system like Twitter or Facebook's timeline.

**Key Concepts:**
- Fan-out on write vs fan-out on read
- Feed ranking algorithms
- Pagination with cursor-based approach
- Real-time feed updates

**Architecture:**
```
Post Creation → Fanout Service → User Feeds (Redis)
                     ↓
              Ranking Algorithm → Sorted Feed
```

**Implementation Highlights:**
- Pre-compute feeds for active users (fan-out on write)
- Implement ranking by recency and engagement
- Use Redis sorted sets for feed storage
- Add cursor-based pagination

---

### Day 21: Circuit Breaker Pattern (JavaScript)
**High-Level Design Concept: Fault Tolerance & Resilience**

Implement the circuit breaker pattern to prevent cascading failures.

**Key Concepts:**
- Circuit states: Closed, Open, Half-Open
- Failure threshold and timeout
- Fallback mechanisms
- Health check probing

**Architecture:**
```
Service Call → Circuit Breaker → External Service
                  ↓ (monitor)
         [Closed → Open → Half-Open]
```

**Implementation Highlights:**
- Track failure rate over sliding window
- Open circuit after threshold reached
- Attempt recovery in half-open state
- Provide fallback responses

---

## Week 4: Advanced Systems & Optimization (Days 22-28)

### Day 22: Content Delivery Network (CDN) Simulator (Python)
**High-Level Design Concept: Edge Caching & Geographic Distribution**

Simulate a CDN to understand content distribution and caching at the edge.

**Key Concepts:**
- Edge server location strategy
- Cache eviction at edge nodes
- Origin pull vs push mechanism
- Geographic request routing

**Architecture:**
```
User Request → DNS Routing → Nearest Edge Server → Origin (if miss)
                                    ↓
                              Edge Cache
```

**Implementation Highlights:**
- Simulate multiple geographic edge locations
- Route requests based on simulated latency
- Implement cache warming strategies
- Track cache hit ratio per region

---

### Day 23: Search Engine Indexer (Python)
**High-Level Design Concept: Inverted Index & Full-Text Search**

Build a simple search engine to understand indexing and ranking.

**Key Concepts:**
- Inverted index structure
- TF-IDF scoring
- Tokenization and stemming
- Query processing

**Architecture:**
```
Documents → Tokenizer → Indexer → Inverted Index
Query → Query Processor → Ranking → Results
```

**Implementation Highlights:**
- Build inverted index: {word: [doc1, doc2, ...]}
- Calculate TF-IDF scores for ranking
- Implement AND/OR query support
- Handle phrase queries

---

### Day 24: Distributed Counter (Node.js)
**High-Level Design Concept: Eventually Consistent Counters**

Implement a distributed counter for high-throughput scenarios like video view counts.

**Key Concepts:**
- Eventual consistency trade-offs
- Write buffering and batching
- Conflict resolution (Last-Write-Wins, CRDT)
- Read-your-writes consistency

**Architecture:**
```
Increment Requests → Buffer → Periodic Flush → Database
Read Request → Cache → Database (if stale)
```

**Implementation Highlights:**
- Buffer increments in memory
- Flush to database every N seconds or M operations
- Use Redis for distributed buffering
- Accept approximate counts for performance

---

### Day 25: Leaderboard System (Python + Redis)
**High-Level Design Concept: Ranked Data Structures**

Create a real-time leaderboard for games or competitions.

**Key Concepts:**
- Sorted sets for O(log N) operations
- Score updates and rank queries
- Time-based leaderboards (daily, weekly)
- Paginated leaderboard views

**Architecture:**
```
Score Update → Redis Sorted Set → Leaderboard Query
                      ↓
         [Top N, Rank of User, Score Range]
```

**Implementation Highlights:**
- Use Redis ZADD for score updates
- Query with ZREVRANGE for top players
- Implement ZRANK for user position
- Support multiple leaderboards with key namespacing

---

### Day 26: Recommendation Engine (Python)
**High-Level Design Concept: Collaborative Filtering**

Build a basic recommendation system for products or content.

**Key Concepts:**
- User-based collaborative filtering
- Item similarity matrices
- Cold start problem
- Precomputation and caching

**Architecture:**
```
User Interactions → Similarity Calculator → Recommendation API
                           ↓
                  Precomputed Scores (cache)
```

**Implementation Highlights:**
- Calculate cosine similarity between users/items
- Implement k-nearest neighbors algorithm
- Precompute recommendations for active users
- Handle new users with popularity-based fallback

---

### Day 27: Distributed Lock Manager (JavaScript)
**High-Level Design Concept: Coordination & Synchronization**

Implement distributed locks to coordinate access to shared resources.

**Key Concepts:**
- Lock acquisition with TTL
- Lock renewal (heartbeat)
- Deadlock prevention
- Redlock algorithm basics

**Architecture:**
```
Client → Lock Manager (Redis) → Lock Acquired/Failed
             ↓
    [lock_key: {owner, ttl, timestamp}]
```

**Implementation Highlights:**
- Use Redis SETNX for atomic lock acquisition
- Implement automatic expiry with TTL
- Add lock renewal for long operations
- Handle lock release and cleanup

---

### Day 28: A/B Testing Framework (React + Python)
**High-Level Design Concept: Experimentation Platform**

Create an A/B testing framework for feature experiments.

**Key Concepts:**
- User bucketing (consistent hashing)
- Feature flags
- Metrics collection
- Statistical significance

**Architecture:**
```
User → Experiment Service → Variant Assignment → Feature Flag
                 ↓
       Analytics & Metrics Collection
```

**Implementation Highlights:**
- Consistent user assignment to variants
- Track conversion events
- Calculate statistical significance
- Support multi-variate testing

---

## Final Week: Integration Projects (Days 29-30)

### Day 29: E-commerce Backend (Python + React)
**High-Level Design Concept: Microservices Architecture**

Build a simplified e-commerce system integrating multiple concepts.

**Combined Concepts:**
- API Gateway for routing
- Product catalog service
- Inventory management with distributed locks
- Order processing with event sourcing
- Payment processing
- Notification service

**Architecture:**
```
Client → API Gateway → [Product, Cart, Order, Payment, Notification Services]
                            ↓
                    [Databases, Message Queue, Cache]
```

**Implementation Highlights:**
- Separate microservices for each domain
- Use message queue for order processing
- Implement distributed transactions (Saga pattern)
- Add rate limiting and caching

---

### Day 30: Real-Time Analytics Dashboard (Full Stack)
**High-Level Design Concept: Streaming Data Pipeline**

Build a real-time analytics system bringing together all learned concepts.

**Combined Concepts:**
- Data ingestion with pub/sub
- Stream processing
- Time-series data storage
- Real-time visualization
- Aggregation and windowing

**Architecture:**
```
Data Sources → Ingestion API → Stream Processor → Time-Series DB
                                      ↓
                        Real-Time Dashboard (WebSocket)
```

**Implementation Highlights:**
- Ingest events via REST API
- Process streams with sliding windows
- Store aggregated metrics in time-series format
- Real-time chart updates via WebSocket
- Support custom metric queries

---

## Conclusion

This 30-day journey takes you through the essential building blocks of modern distributed systems. Each project is designed to teach specific high-level design concepts that are fundamental to building scalable applications.

**Key Takeaways:**

1. **Week 1** laid the foundation with core patterns like hashing, rate limiting, and caching
2. **Week 2** dove into data management with storage systems, indexing, and scheduling
3. **Week 3** explored real-time communication and event-driven architectures
4. **Week 4** tackled advanced topics like CDNs, distributed systems, and machine learning

**Next Steps:**

- Scale these projects to handle higher loads
- Add monitoring and observability
- Implement additional features based on real-world requirements
- Combine multiple projects into larger systems
- Study production systems (Cassandra, Kafka, Redis) to see these patterns in action

**Interview Preparation:**

These projects cover most high-level design questions asked in technical interviews at companies like Google, Amazon, Facebook, and Netflix. Practice explaining your design decisions, trade-offs, and scaling strategies.

---

## Resources for Further Learning

- **Books:** "Designing Data-Intensive Applications" by Martin Kleppmann
- **Courses:** System Design courses on Educative, ByteByteGo
- **Practice:** LeetCode System Design, Pramp mock interviews
- **Open Source:** Study architecture of Redis, Kafka, Cassandra

Happy building! 🚀
