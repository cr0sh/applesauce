# GPU implementation limits by family

## Function arguments

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| Maximum number of vertex attributes, per vertex descriptor<sup>2</sup> | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 |
| Maximum number of entries in the buffer argument table, per graphics or kernel function<sup>2</sup> | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 |
| Maximum number of entries in the texture argument table, per graphics or kernel function<sup>2</sup> | 31 | 31 | 96 | 96 | 128 | 128 | 128 | 128 | 128 | 128 |
| Maximum number of entries in the sampler state argument table, per graphics or kernel functions<sup>2,3</sup> | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 | 16 |
| Maximum number of entries in the threadgroup memory argument table, per kernel function<sup>2</sup> | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 |
| Maximum number of constant buffer arguments in vertex, fragment, tile, or kernel functions<sup>2</sup> | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 | 31 |
| Maximum length of inlined buffer contents using [`setBytes`](https://developer.apple.com/documentation/metal/mtlcomputecommandencoder/setbytes%28_:length:index:%29)<sup>4</sup> | 4 KB | 4 KB | 4 KB | 4 KB | 4 KB | 4 KB | 4 KB | 4 KB | 4 KB | 4 KB |
| Maximum threads per threadgroup<sup>5</sup> | 512 | 512 | 1024 | 1024 | 1024 | 1024 | 1024 | 1024 | 1024 | 1024 |
| Maximum total threadgroup memory allocation | 16,352 B | 16 KB | 32 KB | 32 KB | 32 KB | 32 KB | 32 KB | 32 KB | 32 KB | 32 KB |
| Maximum explicit image block allocation<sup>6</sup> | Not available | Not available | 32 KB | 32 KB | 32 KB | 32 KB | 32 KB | 32 KB | 32 KB | 32 KB |
| Maximum implicit image block allocation<sup>6</sup> | Not available | Not available | 128 KB | 128 KB | 128 KB | 128 KB | 128 KB | 256 KB | 256 KB | 256 KB |
| Threadgroup memory length alignment | 16 B | 16 B | 16 B | 16 B | 16 B | 16 B | 16 B | 16 B | 16 B | 16 B |
| Maximum scalar or vector inputs to a fragment function. (Declare with the `[[stage_in]]` qualifier.)<sup>7</sup> | 60 | 60 | 124 | 124 | 124 | 124 | 124 | 124 | 124 | 124 |
| Maximum number of input components to a fragment function. (Declare with the `[[stage_in]]` qualifier.)<sup>7</sup> | 60 | 60 | 124 | 124 | 124 | 124 | 124 | 124 | 124 | 124 |
| Maximum number of function constants | 65,536 | 65,536 | 65,536 | 65,536 | 65,536 | 65,536 | 65,536 | 65,536 | 65,536 | 65,536 |
| Maximum tessellation factor | Not available | 16 | 16 | 64 | 64 | 64 | 64 | 64 | 64 | 64 |
| Maximum number of viewports and scissor rectangles, per vertex function | 1 | 1 | 1 | 16 | 16 | 16 | 16 | 16 | 16 | 16 |
| Maximum number of raster order groups, per fragment function | Not available | Not available | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| Minimum alignment of buffer layout descriptor stride and attribute descriptor offset | 4 B | 4 B | 4 B | 1 B | 1 B | 1 B | 1 B | 1 B | 1 B | 1 B |
| Maximum size of buffer layout descriptor stride | No limit | No limit | No limit | No limit | No limit | No limit | No limit | No limit | No limit | No limit |

## Argument buffers<sup>8</sup>

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| Maximum number of buffers you can access, per stage, from an argument buffer | 31 | 31 | 96 | 96 | No limit | No limit | No limit | No limit | No limit | No limit |
| Maximum number of textures you can access, per stage, from an argument buffer | 31 | 31 | 96 | 96 | 1 M | 1 M | 1 M | 1 M | 1 M | 1 M |
| Maximum number of samplers you can access, per stage, from an argument buffer | 16 | 16 | 16 | 16 | 128 | 996 | 996 | 500 K | 500 K | 500 K |

## Resources

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| Minimum constant buffer offset alignment | 4 B | 4 B | 4 B | 4 B | 4 B | 4 B | 4 B | 4 B | 4 B | 4 B |
| Maximum 1D texture width | 8192 px | 16,384 px | 16,384 px | 16,384 px | 16,384 px | 16,384 px | 16,384 px | 16,384 px | 32,768 px | 32,768 px |
| Maximum 2D texture width and height | 8192 px | 16,384 px | 16,384 px | 16,384 px | 16,384 px | 16,384 px | 16,384 px | 16,384 px | 32,768 px | 32,768 px |
| Maximum cube map texture width and height | 8192 px | 16,384 px | 16,384 px | 16,384 px | 16,384 px | 16,384 px | 16,384 px | 16,384 px | 32,768 px | 32,768 px |
| Maximum 3D texture width, height, and depth | 2048 px | 2048 px | 2048 px | 2048 px | 2048 px | 2048 px | 2048 px | 2048 px | 2048 px | 2048 px |
| Maximum texture buffer width<sup>9</sup> | 64 M px | 256 M px | 256 M px | 256 M px | 256 M px | 256 M px | 256 M px | 256 M px | 256 M px | 256 M px |
| Maximum number of layers per 1D texture array, 2D texture array, or 3D texture array | 2048 | 2048 | 2048 | 2048 | 2048 | 2048 | 2048 | 2048 | 2048 | 2048 |
| Buffer alignment for copying an existing texture to a buffer | 64 B | 16 B | 16 B | 16 B | 16 B | 16 B | 16 B | 16 B | 16 B | 16 B |
| Maximum counter sample buffer length | 32 KB | 32 KB | 32 KB | 32 KB | 32 KB | 32 KB | 32 KB | 32 KB | 32 KB | 32 KB |
| Maximum number of sample buffers | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 32 | 32 |
| Maximum number of residency sets per queue | Not available | Not available | Not available | Not available | 32 | 32 | 32 | 32 | 32 | 32 |
| Maximum number of residency sets per buffer | Not available | Not available | Not available | Not available | 32 | 32 | 32 | 32 | 32 | 32 |
| Maximum indirect command buffer length | Not available | No limit | No limit | No limit | No limit | No limit | No limit | No limit | No limit | No limit |

## Render targets

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| Maximum number of color render targets per render pass descriptor | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| Maximum size of a point primitive | 511 | 511 | 511 | 511 | 511 | 511 | 511 | 511 | 511 | 511 |
| Maximum explicit image block size, per pixel, per sample, when using multiple color render targets | Not available | Not available | 64 B | 64 B | 64 B | 64 B | 64 B | 64 B | 64 B | 64 B |
| Maximum implicit image block size, per pixel, per sample, when using multiple color render targets | 32 B | 32 B | 64 B | 64 B | 64 B | 128 B | 128 B | 128 B | 128 B | 128 B |
| Maximum visibility query offset | 65,528 B | 65,528 B | 65,528 B | 65,528 B | 65,528 B | 256 KB | 256 KB | 256 KB | 256 KB | 256 KB |
| Maximum sample count in render passes with MSAA | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 8 | 8 |
| Maximum tile size in render passes without MSAA | 32 x 32 | 32 x 32 | 32 x 32 | 32 x 32 | 32 x 32 | 32 x 32 | 32 x 32 | 32 x 32 | 32 x 32 | 32 x 32 |
| Maximum tile size in render passes with 2x MSAA | 32 x 32 | 32 x 32 | 32 x 32 | 32 x 32 | 32 x 32 | 32 x 32 | 32 x 32 | 32 x 32 | 32 x 32 | 32 x 32 |
| Maximum tile size in render passes with 4x MSAA | 32 x 16 | 32 x 16 | 32 x 16 | 32 x 16 | 32 x 16 | 32 x 16 | 32 x 16 | 32 x 16 | 32 x 16 | 32 x 16 |
| Maximum tile size in render passes with 8x MSAA | Not available | Not available | Not available | Not available | Not available | Not available | Not available | Not available | 16 x 16 | 16 x 16 |

## Feature limits

| GPU family<sup>1</sup> | `Apple2` | `Apple3` | `Apple4` | `Apple5` | `Apple6` | `Apple7` | `Apple8` | `Apple9` | `Apple10` | `Apple11` |
|---|---|---|---|---|---|---|---|---|---|---|
| Maximum number of fences | 32,768 | 32,768 | 32,768 | 32,768 | 32,768 | 32,768 | 32,768 | 32,768 | 32,768 | 32,768 |
| Maximum number of I/O commands per buffer | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 | 8192 |
| Maximum vertex count for vertex amplification | Not available | Not available | Not available | Not available | 2 | 8 | 8 | 8 | 8 | 8 |
| Maximum threadgroups per object shader grid | Not available | Not available | Not available | Not available | Not available | No limit | No limit | No limit | No limit | No limit |
| Maximum threadgroups per mesh shader grid<sup>10</sup> | Not available | Not available | Not available | Not available | Not available | 1024 | 1024 | 1,048,575 | 4,194,303 | 4,194,303 |
| Maximum payload in mesh shader pipeline<sup>11</sup> | Not available | Not available | Not available | Not available | Not available | 16,384 B | 16,384 B | 16,384 B | 16,384 B | 16,384 B |
| Largest number of levels a ray-tracing intersector can traverse in an acceleration structure<sup>12</sup> | Not available | Not available | Not available | Not available | 32 | 32 | 32 | 32 | 32 | 32 |
| Largest number of levels a ray-tracing intersection query can traverse in an acceleration structure<sup>12</sup> | Not available | Not available | Not available | Not available | 16 | 16 | 16 | 16 | 16 | 16 |
| Maximum texture view pool entries | Not available | Not available | Not available | Not available | Not available | 128 million | 128 million | 256 million | 256 million | 256 million |
| Maximum performance counter heaps (per process) | Not available | Not available | Not available | Not available | Not available | 32 | 32 | 32 | 32 | 32 |
| Minimum alignment of intersection function buffer | Not available | Not available | Not available | Not available | Not available | 64 B | 64 B | 64 B | 64 B | 64 B |
| Minimum alignment of intersection function buffer stride | Not available | Not available | Not available | Not available | Not available | 8 B | 8 B | 8 B | 8 B | 8 B |
| Maximum size of intersection function buffer stride | Not available | Not available | Not available | Not available | Not available | 4096 B | 4096 B | 4096 B | 4096 B | 4096 B |

1. See [`MTLGPUFamily`](https://developer.apple.com/documentation/metal/mtlgpufamily) for each GPU family’s enumeration constant. All Metal 3 and Metal 4 devices support at least the limits listed in the [`Apple7`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple7) column.
2. These values are identical to the maximum number of bindings in an `MTL4ArgumentTable` of the same type.
3. Inline `constexpr` samplers that you declare in [Metal Shading Language](https://developer.apple.com/metal/Metal-Shading-Language-Specification.pdf) (MSL) code count toward the limit. For example, for a feature set limit of 16, you can have 12 API samplers and 4 language samplers (16 total), but you can’t have 12 API samplers and 6 language samplers (18 total).
4. Inlined buffer contents populate through functions like [`setBytes`](https://developer.apple.com/documentation/metal/mtlcomputecommandencoder/setbytes%28_:length:index:%29), and its variants for specific render stages. Noninlined buffer contents that you access through [`MTLBuffer`](https://developer.apple.com/documentation/metal/mtlbuffer) or it’s GPU virtual address are limited only by the size of that buffer.
5. The values in this row are the theoretical maximum number of threads per threadgroup. Check the actual maximum by inspecting the [`MTLComputePipelineState.maxTotalThreadsPerThreadgroup`](https://developer.apple.com/documentation/metal/mtlcomputepipelinestate/maxtotalthreadsperthreadgroup) property at runtime.
6. You can allocate memory between `imageblock` and `threadgroup` memory, but the sum of these allocations can’t exceed the maximum total image block memory limit. Some feature sets can’t access image block memory directly, but they can access threadgroup memory. Which image block memory limit applies depends on the shader’s usage of either implicit or explicit image block layout; see the Metal Shading Language specification for details.
7. A vector counts as n scalars, where n is the number of components in the vector. The iOS and tvOS feature sets only reach the maximum number of inputs if you don’t exceed the maximum number of input components. For example, you can have 60 float inputs (components), but you can’t have 60 `float4` inputs, which total 240 components.
8. The limits apply to the items you place in the argument buffers you bind directly and in the argument buffers you can access indirectly through your bound argument buffers.
9. The maximum texture buffer width, in pixels, is also limited by [`MTLDevice.maxBufferLength`](https://developer.apple.com/documentation/metal/mtldevice/maxbufferlength) divided by the size of a pixel, in bytes, as well as available memory.
10. Mesh shaders can use up to 4 GB of payload and mesh geometry per draw for devices in the [`Apple7`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple7) and [`Apple8`](https://developer.apple.com/documentation/metal/mtlgpufamily/apple8) GPU families.
11. Mesh shaders that have a `[[threadgroups_per_grid]]` or `[[threads_per_grid]]` parameter reduce the available payload size by 16 bytes. Viewing a mesh shader’s geometry in the Metal debugger (within Xcode) reduces the available payload by 16 bytes. The total payload size reduction can be 32 bytes.
12. The value includes one level for the primitive acceleration structure, which leaves the remaining levels for instance acceleration structures.

---
[← Metal feature availability by GPU family](02-metal-feature-availability-by-gpu-family.md) · [↑ Contents](README.md) · [Texture capabilities by pixel format →](04-texture-capabilities-by-pixel-format.md)
