# Interview Prep Repository Tracker

A complete index of all folders and files in this repository for quick interview revision and progress tracking.

---

## 1. `AI Codes/`
- [ ] `end_to_end_rag_langgraph.py` — End-to-end RAG (Retrieval-Augmented Generation) pipeline using LangGraph.
- [ ] `structured_output_pydantic.py` — Guaranteed JSON extraction using `with_structured_output(Schema)` and Pydantic.
- [ ] `tool_calling_agent_langgraph.py` — LangGraph agent with `@tool`, `ToolNode`, and `tools_condition`.
- [ ] `hybrid_search_rerank.py` — Hybrid search (Dense + BM25) merged with Reciprocal Rank Fusion (RRF).

## 2. `ML_Codes/`
- [ ] `ml_code.py` — End-to-end ML & NLP pipeline (Pandas, NLTK/spaCy, TF-IDF, Random Forest, Seaborn/Plotly, Streamlit).
- [ ] `unsupervised_supervised_reinforcement.py` — Overview/examples of Supervised, Unsupervised, and Reinforcement Learning.

## 3. `Codes/Array & List Questions/`
- [ ] `find_duplicates.py` — Find duplicate numbers in a list (`O(n)` using `seen` and `added` sets).
- [ ] `find_missing_number.py` — Find the missing number in a sequence.
- [ ] `flatten_nested_list.py` — Flatten arbitrarily nested lists using recursion.
- [ ] `merge_two_sorted_lists.py` — Merge two sorted lists using two pointers (`O(n + m)`).
- [ ] `move_zeros_to_end.py` — Move all `0`s to the end in-place using two pointers (`O(n)`).
- [ ] `reverse_array.py` — Reverse an array.
- [ ] `rotate_array.py` — Rotate array right by `k` steps in-place (3-step reversal, `O(1)` space).
- [ ] `rotate_array_simple_slicing.py` — Rotate right/left and reverse array using Python slicing.
- [ ] `single_largest_element.py` — Find the largest element in a list.
- [ ] `second_largest_element.py` — Find the second largest unique element in one pass (`float("-inf")`).
- [ ] `two_sum.py` — Find indices of two numbers summing to `target` using a hash map (`O(n)`).
- [ ] `three_sum.py` — Find all unique triplets summing to `0` using sorting + two pointers (`O(n^2)`).
- [ ] `max_subarray_kadane.py` — Maximum contiguous subarray sum using Kadane's Algorithm (`O(n)`).
- [ ] `longest_substring_without_repeating.py` — Longest substring without repeating characters using Sliding Window + Set (`O(n)`).
- [ ] `merge_intervals.py` — Merge overlapping intervals after sorting (`O(n log n)`).
- [ ] `best_time_to_buy_sell_stock.py` — Maximum single-pass profit from one buy and one sell (`O(n)`).
- [ ] `binary_search.py` — Iterative binary search + first occurrence (`O(log n)`).

## 4. `Codes/Basic Math & Logic Questions/`
- [ ] `armstrong_number.py` — Check if a number is an Armstrong number.
- [ ] `fibonacci_series.py` — Generate Fibonacci series.
- [ ] `fizzbuzz.py` — Classic FizzBuzz logic.
- [ ] `prime_number_check.py` — Check whether a number is prime.

## 5. `Codes/Dictionary & Hashing Questions/`
- [ ] `group_anagrams.py` — Group anagrams together using hashing.
- [ ] `invert_dictionary.py` — Swap keys and values in a dictionary.
- [ ] `merge_two_dictionaries.py` — Merge two dictionaries.
- [ ] `top_k_frequent.py` — Find the top `k` most frequent elements.

## 6. `Codes/FastAPI & Python Backend Coding Snippets/`
- [ ] `async_background_task.py` — FastAPI async endpoints & background tasks.
- [ ] `custom_error_handling.py` — Custom exception handlers in FastAPI.
- [ ] `dependency_injection.py` — FastAPI `Depends` dependency injection.
- [ ] `path_query_params.py` — Path and query parameters in FastAPI.
- [ ] `post_pydantic_validation.py` — POST endpoints with Pydantic request validation.
- [ ] `jwt_auth_middleware.py` — Bearer token verification in a FastAPI `Depends` dependency.
- [ ] `streaming_sse_endpoint.py` — Token-by-token `StreamingResponse` (SSE) for LLM streaming.
- [ ] `rate_limiter_or_ttl_cache.py` — `@lru_cache` and in-memory `TTLCache` using `OrderedDict`.

## 7. `Codes/OOPS/`
- [ ] `01_class_object_constructor_state.py` — Class, Object, `__init__`, `self`, class vs instance state.
- [ ] `02_decorators_in_oops.py` — `@property`, `@<name>.setter`, `@classmethod`, `@staticmethod`.
- [ ] `03_encapsulation_and_abstraction.py` — Private attributes (`__pin`) and `ABC` / `@abstractmethod`.
- [ ] `04_inheritance_and_polymorphism.py` — `super()`, method overriding, and polymorphism.
- [ ] `oops_basics_interview.py` — Combined all-in-one OOPs reference.

## 8. `Codes/Pattern Questions/`
- [ ] `centered_pyramid.py` — Centered star/number pyramid pattern.
- [ ] `diamond_pattern.py` — Diamond star pattern.
- [ ] `floyds_triangle.py` — Floyd's triangle pattern.
- [ ] `hollow_square.py` — Hollow square pattern.
- [ ] `inverted_right_triangle.py` — Inverted right-angled triangle pattern.
- [ ] `number_palindrome_pyramid.py` — Number palindrome pyramid pattern.
- [ ] `pascals_triangle.py` — Pascal's triangle pattern.
- [ ] `right_angled_triangle.py` — Right-angled triangle pattern.

## 9. `Codes/String Manipulation Questions/`
- [ ] `anagram_check.py` — Check if two strings are anagrams.
- [ ] `count_vowels_consonants.py` — Count vowels and consonants in a string.
- [ ] `first_non_repeating_char.py` — Find the first non-repeating character.
- [ ] `first_non_repeating_char_time_complexity.py` — First non-repeating character with a `@timer_decorator`.
- [ ] `Highest_Count_of_a_Letter_in_a_String.py` — Find the character with the highest frequency.
- [ ] `longest_word.py` — Find the longest word in a string.
- [ ] `palindrome_check.py` — Check if a string is a palindrome.
- [ ] `remove_duplicates.py` — Remove duplicate characters while preserving order.
- [ ] `reverse_each_word.py` — Reverse each word in a sentence.
- [ ] `Reverse_Words_in_a_String.py` — Reverse the order of words in a string.
- [ ] `string_compression.py` — Compress consecutive repeating characters (e.g. `"aaabbc"` -> `"a3b2c1"`).
- [ ] `valid_parentheses.py` — Check balanced brackets using a stack (`O(n)`).
- [ ] `longest_common_prefix.py` — Find the longest common prefix across strings.
- [ ] `roman_to_integer.py` — Convert Roman numerals to integers in a single pass (`O(n)`).

## 10. `Codes/Python Internals & Concurrency/`
- [ ] `custom_decorators_with_args.py` — `@timer` and `@retry(max_attempts=3)` decorators with `functools.wraps`.
- [ ] `generators_and_iterators.py` — Lazy line-by-line processing with `yield` (`O(1)` space).
- [ ] `context_manager_with.py` — Custom context managers using `__enter__`/`__exit__` and `@contextmanager`.
- [ ] `asyncio_gather_concurrency.py` — Concurrent I/O with `asyncio.gather()` and `asyncio.Semaphore`.
- [ ] `shallow_vs_deep_copy.py` — `copy.copy` vs `copy.deepcopy` and the mutable default argument trap.
