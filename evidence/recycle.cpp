// Run from the root of the submitted source package. Use only a new scratch image.
#include "tileflow/disk.hpp"
#include <filesystem>
#include <fstream>
#include <iostream>
#include <iterator>
#include <stdexcept>
using namespace tileflow;
void check(bool condition) { if(!condition) throw std::runtime_error("probe invariant failed"); }
int main(int argc,char** argv) {
    check(argc==2);
    const std::string image=argv[1];
    check(!std::filesystem::exists(image) && !std::filesystem::exists(image+".tileflow-journal"));
    std::ifstream f("web/demo.png",std::ios::binary);
    const Bytes input(std::istreambuf_iterator<char>(f),{});
    check(input.size()==635084);
    const std::string a="/jobs/1/source", b="/jobs/1/copy";
    auto record=[](const Disk& disk,const char* state,const std::string& file){
        const auto s=disk.stats();
        std::cout<<state<<','<<s.free_blocks<<','<<s.free_inodes;
        if(!file.empty()){
            auto v=disk.inspect(file,0,false,true);
            std::cout<<','<<v.target.inode<<','<<v.file_blocks<<','<<v.index_blocks.size();
        }else std::cout<<",,,";
        std::cout<<','<<disk.inspect("/jobs/1").file_blocks<<'\n';
        return s;
    };
    const auto same=[](DiskStats x,DiskStats y){return x.free_blocks==y.free_blocks && x.free_inodes==y.free_inodes;};
    DiskStats base{},written{};
    std::cout<<"stage,free_blocks,free_inodes,file_inode,payload_blocks,index_blocks,directory_blocks\n";
    {
        Disk d(image,16*1024*1024);
        d.mkdir("/jobs"); d.mkdir("/jobs/1");
        base=record(d,"empty", "");
        d.put(a,input); check(d.read(a)==input);
        written=record(d,"source",a);
        auto first=d.inspect(a,0,false,true);
        d.remove(a); check(!d.exists(a));
        check(same(base,record(d,"deleted","")));
        const auto bits=d.inspect("/jobs/1",0,true).bitmap;
        for (auto id : first.pointers) check(!(bits.at(id/8)&(1u<<(id%8))));
        for (auto id : first.index_blocks) check(!(bits.at(id/8)&(1u<<(id%8))));
        d.put(b,input); check(d.read(b)==input);
        check(same(written,record(d,"copy",b)));
        auto next=d.inspect(b,0,false,true);
        check(first.target.inode==next.target.inode && first.pointers==next.pointers &&
              first.index_blocks==next.index_blocks && next.pointers.size()==156);
    }
    {
        Disk d(image,16*1024*1024);
        check(!d.exists(a) && d.read(b)==input);
        check(same(written,record(d,"reopened",b)));
        d.remove(b);
        check(same(base,record(d,"cleared","")));
    }
}
