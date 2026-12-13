# 7 Metal Performance Primitives

All OS: Metal 4 and later support Metal Performance Primitives.

Metal Performance Primitives is a library of optimized primitives that are designed to be efficient, portable, and performant on Apple silicon. The header `<MetalPerformancePrimitives/ MetalPerformancePrimitives.h>` defines these functions within the namespace `mpp`. The `tensor_ops` namespace, which resides beneath the `mpp` namespace, contains functions that operate on tensors, including matrix multiplication and convolution. The functions that operate on tensor, Tensor Operations (TensorOps), use `tensor` and `cooperative_tensors` (see section 2.22) and have been tuned for Apple silicon GPUs. For a list of supported GPU families, refer to the [Metal Feature Set Tables](https://developer.apple.com/metal/Metal-Feature-Set-Tables.pdf) at developer.apple.com. When instantiating a TensorOp, you pass the scope of execution for the operation, where scope is the number of threads cooperating to execute the operation (see section 7.1). Refer to [Metal Performance Primitives (MPP) Programming Guide](https://developer.apple.com/download/files/Metal-Performance-Primitives-Programming-Guide.pdf) for performance optimization tips and best practices.

## Sections

- [7.1 Execution Scopes](7.1-execution-scopes.md)
- [7.2 Tensor Operations (TensorOps)](7.2-tensor-operations-tensorops.md)

[↑ Contents](../README.md)
