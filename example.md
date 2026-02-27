<!-- Page-header -->
**CUDA C++ Programming Guide, Release 12.8**

<!-- Table -->

| Thread Scope | Description |
| --- | --- |
| cuda::threadscope::threadscope_thread | Only the CUDA thread which initiated asynchronous op- erations synchronizes. |
| cuda::threadscope::threadscope_block | All or any CUDA threads within the same thread block as the initiating thread synchronizes. |
| cuda::threadscope::threadScope_device | All or any CUDA threads in the same GPU device as the initiating thread syn- chronizes. |
| cuda::threadscope::threadscope_system | All or any CUDA or CPU threads in the same system as the initiating thread syn- chronizes. |


<!-- Text -->
These thread scopes are implemented as extensions to standard C++ in the CUDA Standard C++ library.

<!-- Section-header -->
## 5.6. Compute Capability

<!-- Text -->
The _compute capability_ of a device is represented by a version number, also sometimes called its “SM version”. This version number identifies the features supported by the GPU hardware and is used by applications at runtime to determine which hardware features and/or instructions are available on the present GPU.

<!-- Text -->
The compute capability comprises a major revision number X and a minor revision number Y and is denoted by X.Y.

<!-- Text -->
Devices with the same major revision number are of the same core architecture. The major revision number is 9 for devices based on the _NVIDIA Hopper GPU_ architecture, 8 for devices based on the _NVIDIA Ampere GPU_ architecture, 7 for devices based on the _Volta_ architecture, 6 for devices based on the _Pascal_ architecture, 5 for devices based on the _Maxwell_ architecture, and 3 for devices based on the _Kepler_ architecture.

<!-- Text -->
The minor revision number corresponds to an incremental improvement to the core architecture, possibly including new features.

<!-- Text -->
_Turing_ is the architecture for devices of compute capability 7.5, and is an incremental update based on the _Volta_ architecture.

<!-- Text -->
_CUDA-Enabled GPUs_ lists of all CUDA-enabled devices along with their compute capability. _Compute Capabilities_ gives the technical specifications of each compute capability.

<!-- Footnote -->
**Note:** The compute capability version of a particular GPU should not be confused with the CUDA version (for example, CUDA 7.5, CUDA 8, CUDA 9), which is the version of the CUDA _software platform_. The CUDA platform is used by application developers to create applications that run on many generations of GPU architectures, including future GPU architectures yet to be invented. While new versions

<!-- Page-footer -->
**5.6. Compute Capability**<br> 19
