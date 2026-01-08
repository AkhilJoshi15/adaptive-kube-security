// eBPF program stub for syscall monitoring
#include <linux/bpf.h>
#include <bpf/bpf_helpers.h>

SEC("tracepoint/syscalls/sys_enter_execve")
int trace_execve(void *ctx) {
    // In real implementation, event data is pushed to ring buffer
    return 0;
}

char LICENSE[] SEC("license") = "GPL";
