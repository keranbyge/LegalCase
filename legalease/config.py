import os
from dataclasses import dataclass
from dotenv import load_dotenv
load_dotenv()
MAX_BYTES = 25 * 1024 * 1024
MAX_PAGES = 200
MAX_CHUNKS = 500
MAX_CHARS = 800
@dataclass(frozen=True)
class Settings:
    project: str = ''
    location: str = 'global'
    model: str = ''
    @classmethod
    def from_env(cls):
        return cls(os.getenv('GOOGLE_CLOUD_PROJECT','').strip(), os.getenv('GOOGLE_CLOUD_LOCATION','global').strip() or 'global', os.getenv('GEMINI_MODEL','').strip())
    def validate(self):
        if not self.project or not self.model:
            raise ValueError('Set GOOGLE_CLOUD_PROJECT and GEMINI_MODEL in .env; authenticate with gcloud ADC.')
