# 3 Applications in Advanced Kernels

Many machine learning applications implement advanced fused operations to reduce overall memory traffic and achieve peak compute performance at a full network level. The `mpp::tensor_ops` APIs are designed with these use cases in mind, allowing you to embed an accelerated matmul operation into part of a larger kernel design. Both source and destination tensors can reference memory from either a `device` or `threadgroup` address space. Additionally, the source and destination operands may each be a `cooperative_tensor`, enabling fusion in fast thread-local memory.

## Sections

- [3.1 Cooperative Tensors](3.1-cooperative-tensors.md)
- [3.2 Postfix Fusion](3.2-postfix-fusion.md)

[↑ Contents](../README.md)
