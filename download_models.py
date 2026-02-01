import os
import requests
from tqdm import tqdm

def download_file(url, destination):
    """
    Download a file from a URL with progress bar
    """
    response = requests.get(url, stream=True)
    total_size = int(response.headers.get('content-length', 0))
    
    with open(destination, 'wb') as file, tqdm(
        desc=os.path.basename(destination),
        total=total_size,
        unit='iB',
        unit_scale=True,
        unit_divisor=1024,
    ) as pbar:
        for data in response.iter_content(chunk_size=1024):
            size = file.write(data)
            pbar.update(size)

def main():
    # Create models directory if it doesn't exist
    if not os.path.exists('models'):
        os.makedirs('models')

    # Dictionary of model files and their Hugging Face URLs
    model_files = {
        'disease_prediction_model.pkl': 'https://huggingface.co/ak5249/disease-prediction/resolve/main/disease_prediction_model.pkl',
        'medical_rf.pkl': 'https://huggingface.co/ak5249/disease-prediction/resolve/main/medical_rf.pkl'
    }

    print("Starting download of model files...")
    for filename, url in model_files.items():
        print(f"\nDownloading {filename}...")
        destination = os.path.join('models', filename)
        try:
            download_file(url, destination)
            print(f"Successfully downloaded {filename}")
        except Exception as e:
            print(f"Error downloading {filename}: {str(e)}")

    print("\nAll downloads completed!")

if __name__ == "__main__":
    main() 