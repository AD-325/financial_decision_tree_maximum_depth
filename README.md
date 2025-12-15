# Financial Decision Tree - Maximum Depth

Find the maximum depth of a binary decision tree for financial product recommendations.

## Clarifying Questions

1. Are we counting nodes or edges? *(This solution counts nodes)*
2. Should empty tree return 0 or raise error? *(Returns 0)*
3. Expected maximum tree size? *(Affects stack overflow risk)*
4. Static or dynamic tree during runtime?

## Complexity

| Metric | Value |
|--------|-------|
| Time | O(n) - visit each node once |
| Space | O(h) - recursion stack depth |

*h = height: O(log n) balanced, O(n) skewed*

## Test Cases

**Normal (4):** Balanced tree, unbalanced tree, sample financial tree, depth-2 tree

**Edge (4):** Empty tree→0, single node→1, left-skewed, right-skewed

## Usage

```bash
# Run solution
python max_depth.py

# Run tests
python -m unittest test_max_depth -v
```

## Example Output

```
Maximum Depth: 4
Max questions a customer faces: 4
```