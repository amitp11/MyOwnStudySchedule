---

**Java Topics**

**8) Code Review**

They may show code and ask improvements.

Check for:

- Naming conventions
- Null handling
- Exception handling
- Performance
- Readability

Questions:

- What will you improve?
- Any performance issue?
- Thread-safe?

---

**9) Thread Safety**

Must know.

Questions:

- Is HashMap thread-safe? → No
- Is ArrayList thread-safe? → No
- Is Vector thread-safe? → Yes (legacy)

Ways to make thread-safe:

- synchronized
- Locks
- Concurrent collections

Examples:

- ConcurrentHashMap
- CopyOnWriteArrayList

---

**10) Constructor Injection**

Spring favorite topic.

Example:

@Service  
public class UserService {  
   private final UserRepo repo;  
  
   public UserService(UserRepo repo){  
      this.repo = repo;  
   }  
}

Why preferred?

- Immutable dependencies
- Easier testing
- Better than field injection

---

**11) Naming Conventions**

Expect code review questions.

Bad:

int x;

Good:

int employeeCount;

Class → PascalCase  
Methods/Variables → camelCase  
Constants → UPPER_CASE

---

**12) System.out.println()**

Interviewers may ask why not use it.

Why avoid?

- Not production-ready
- No log levels
- Performance overhead

Use:

- SLF4J
- Logback
- Log4j

---

**JVM / GC Topics**

**13) Garbage Collection**

Very important.

Prepare:

- Heap memory
- Young Gen
- Old Gen
- Minor GC
- Major GC
- Full GC

Common question:  
How does GC work?

---

**14) Why ArrayList over LinkedList?**

Frequently asked.

**ArrayList Advantages**

- Better cache locality
- Fast random access → O(1)
- Less memory overhead

**LinkedList Problems**

- Extra memory for pointers
- Poor cache locality
- Slower traversal

Why preferred in Java apps?  
Mostly read-heavy workloads.

Use LinkedList only when:

- Frequent insertions/deletions in middle

---

**Final Advice**

Prepare these deeply:

1. HashMap
2. GC
3. Thread Safety
4. ArrayList vs LinkedList
5. Sliding Window
6. Prefix Sum
7. Stack / Queue / Priority Queue

Biggest focus seems to be:  
**DSA logic + Java internals + clean coding + problem-solving.**