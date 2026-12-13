# 4 Address Spaces

The Metal memory model describes the behavior and structure of memory objects in MSL programs. An address space attribute specifies the region of memory from where buffer memory objects are allocated. These attributes describe disjoint address spaces that can also specify access restrictions:

- `device` (see section 4.1)
- `constant` (see section 4.2)
- `thread` (see section 4.3)
- `threadgroup` (see section 4.4)
- `threadgroup_imageblock` (see section 4.5)
- `ray_data` (see section 4.6)
- `object_data` (see section 4.7)

All OS: Metal 1 and later support the `device`, `threadgroup`, `constant`, and `thread` attributes. Metal 2.3 and later support `ray_data` attributes. Metal 3 and later support `object_data` attributes. iOS: Metal 2 and later support the `threadgroup_imageblock` attribute. macOS: Metal 2.3 and later support the `threadgroup_imageblock` attribute. iPadOS and visionOS: Metal supports the `threadgroup_imageblock` attribute.

All arguments to a graphics or kernel function that are a pointer or reference to a type needs to be declared with an address space attribute. For graphics functions, an argument that is a pointer or reference to a type needs to be declared in the `device` or `constant` address space. For kernel functions, an argument that is a pointer or reference to a type needs to be declared in the `device`, `threadgroup`, `threadgroup_imageblock`, or `constant` address space. The following example introduces the use of several address space attributes. (The `threadgroup` attribute is supported here for the pointer `l_data` only if `foo` is called by a kernel function, as detailed in section 4.4.)

```metal
void foo(device int *g_data,
         threadgroup int *l_data,
         constant float *c_data)
{…}
```

The address space for a variable at program scope needs to be `constant`.

Any variable that is a pointer or reference needs to be declared with one of the address space attributes discussed in this section. If an address space attribute is missing on a pointer or reference type declaration, a compilation error occurs.

## Sections

- [4.1 Device Address Space](4.1-device-address-space.md)
- [4.2 Constant Address Space](4.2-constant-address-space.md)
- [4.3 Thread Address Space](4.3-thread-address-space.md)
- [4.4 Threadgroup Address Space](4.4-threadgroup-address-space.md)
- [4.5 Threadgroup Imageblock Address Space](4.5-threadgroup-imageblock-address-space.md)
- [4.6 Ray Data Address Space](4.6-ray-data-address-space.md)
- [4.7 Object Data Address Space](4.7-object-data-address-space.md)
- [4.8 Memory Coherency](4.8-memory-coherency.md)

[↑ Contents](../README.md)
