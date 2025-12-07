#ifndef ICMP_H
#define ICMP_H

#include "config.h"
#include "utils.h"
#include <JuceHeader.h>
#include <chrono>
#include <fstream>
#include <sstream>
#include <thread>
#include <utility>

#ifdef _WIN32
#include <io.h>
#else
#include <unistd.h>
#endif

class ICMP : public Thread {
public:
    ICMP() = delete;

    ICMP(const ICMP &) = delete;

    ICMP(const ICMP &&) = delete;

    explicit ICMP(std::string self, ICMPProcessorType processFunc) : Thread("ICMP"), self_ip(std::move(self)), process(std::move(processFunc)) {
        fprintf(stderr, "\t\tICMP Thread Start\n");
    }

    ~ICMP() override {
        this->signalThreadShouldExit();
        this->waitForThreadToExit(1000);
    }

    void run() override {
        while (!threadShouldExit()) {
            // Read from pipe (file-based for cross-platform compatibility)
            std::ifstream pipe("./py2cpp");
            if (pipe.is_open() && pipe.good()) {
                std::string dst_ip_addr;
                ICMPFrameType frame;
                pipe >> frame.ip >> dst_ip_addr >> frame.type >> frame.identifier >> frame.seq >> frame.payload;
                pipe.close();
                if (!frame.ip.empty() && dst_ip_addr == self_ip) {
                    std::cerr << "receive: " << frame.ip << " " << dst_ip_addr << " " << frame.type << " " << frame.identifier << " " << frame.seq << " " << frame.payload
                              << std::endl;
                    process(frame);
                    // Clear the file after reading
#ifdef _WIN32
                    std::ofstream clearFile("./py2cpp", std::ios::trunc);
                    clearFile.close();
#else
                    truncate("./py2cpp", 0);
#endif
                }
            }
            std::this_thread::sleep_for(std::chrono::milliseconds(10));
        }
    }

    static void send(const ICMPFrameType &frame) {
        // Write to pipe (file-based for cross-platform compatibility)
        std::ofstream pipe("./cpp2py", std::ios::app);
        if (pipe.is_open()) {
            pipe << frame.type << ' ' << frame.ip << ' ' << frame.identifier << ' ' << frame.seq << ' ' << frame.payload << std::endl;
            pipe.close();
            fprintf(stderr, "\t\tICMP sent\n");
        }
    }

private:
    std::string self_ip;
    ICMPProcessorType process;
};

#endif//ICMP_H
