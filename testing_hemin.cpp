#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <piper.h>

// Function to get RAM usage in KB (Linux-specific)
size_t getMemoryUsageKB() {
    std::ifstream stat_stream("/proc/self/status", std::ios_base::in);
    std::string line;
    while (std::getline(stat_stream, line)) {
        if (line.substr(0, 6) == "VmRSS:") { // Resident Set Size (RAM used)
            std::istringstream iss(line);
            std::string key;
            size_t value;
            std::string unit;
            iss >> key >> value >> unit;
            return value; // in KB
        }
    }
    return 0;
}

int main() {
    // Show RAM before initializing Piper
    std::cout << "RAM before Piper init: " << getMemoryUsageKB() << " KB" << std::endl;

    // Create Piper synthesizer
    piper_synthesizer *synth = piper_create(
        "/home/gigant/piper1-gpl/ONNX/final_model_epoch_2756.onnx",
        "/home/gigant/piper1-gpl/ONNX/final_model_epoch_2756.onnx.json",
        nullptr // can be NULL if using custom phonemes
    );

    // Show RAM after Piper init
    std::cout << "RAM after Piper init: " << getMemoryUsageKB() << " KB" << std::endl;

    // Open output raw audio file
    std::ofstream audio_stream("output.raw", std::ios::binary);

    // Default synthesis options
    piper_synthesize_options options = piper_default_synthesize_options(synth);
    // options.length_scale = 2;  // Example modification
    // options.speaker_id = 5;    // Example modification

    // Start synthesis
    piper_synthesize_start(
        synth,
        "prsiar: rh‌ngh‌ keʃh‌ lh‌ leduani siasiih‌kaniʃ hh‌bet?",
        &options
    );

    // Write audio chunks to file
    piper_audio_chunk chunk;
    while (piper_synthesize_next(synth, &chunk) != PIPER_DONE) {
        audio_stream.write(reinterpret_cast<const char *>(chunk.samples),
                           chunk.num_samples * sizeof(float));
    }

    // Show RAM after synthesis
    std::cout << "RAM after synthesis: " << getMemoryUsageKB() << " KB" << std::endl;

    // Clean up
    piper_free(synth);
    audio_stream.close();

    std::cout << "Synthesis complete! Audio saved as output.raw" << std::endl;
    return 0;
}



// sox -r 22050 -c 1 -e float -b 32 output.raw output.wav
// export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/home/gigant/piper1-gpl/libpiper/install/lib
// g++ testing_hemin.cpp -I/home/gigant/piper1-gpl/libpiper/include -L/home/gigant/piper1-gpl/libpiper/build -lpiper -o program
// export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/home/gigant/piper1-gpl/libpiper/install