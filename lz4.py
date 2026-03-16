#!/usr/bin/env python3
"""LZ4-style compression — fast dictionary-based."""
def compress(data):
    if not data:return b""
    result=[];i=0;n=len(data);ht={}
    while i<n:
        best_len=0;best_off=0
        if i>=1:
            for back in range(1,min(i+1,4096)):
                l=0
                while i+l<n and l<255 and data[i+l]==data[i-back+l]:l+=1
                if l>best_len:best_len=l;best_off=back
        if best_len>=4:
            result.append((1,best_off,best_len))
            i+=best_len
        else:result.append((0,data[i]));i+=1
    out=bytearray()
    for item in result:
        if item[0]==0:out.append(0);out.append(item[1] if isinstance(item[1],int) else ord(item[1]))
        else:out.append(1);out.extend(item[1].to_bytes(2,"little"));out.append(item[2])
    return bytes(out)
def decompress(data):
    result=bytearray();i=0
    while i<len(data):
        if data[i]==0:result.append(data[i+1]);i+=2
        else:off=int.from_bytes(data[i+1:i+3],"little");ln=data[i+3]
            ;start=len(result)-off
            for j in range(ln):result.append(result[start+j])
            i+=4
    return bytes(result)
def main():
    text=b"ABCABCABCABCABC"
    c=compress(text);d=decompress(c)
    print(f"Original: {len(text)}, Compressed: {len(c)}, Match: {d==text}")
if __name__=="__main__":main()
