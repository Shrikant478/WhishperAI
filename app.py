from flask import Flask, request, jsonify, render_template, send_file
from werkzeug.utils import secure_filename
import os
import logging
from dotenv import load_dotenv

# Import custom modules
from whisper_blog.audio_processor import AudioProcessor
from whisper_blog.content_generator import ContentGenerator
from whisper_blog.seo_optimizer import SEOOptimizer

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Configuration
app.config['UPLOAD_FOLDER'] = os.path.join(os.getcwd(), 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'wav', 'mp3', 'm4a', 'flac', 'ogg', 'webm'}

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    """Render the main upload page"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_audio():
    """Handle audio file upload and processing"""
    try:
        if 'audio' not in request.files:
            return jsonify({'error': 'No audio file provided'}), 400

        file = request.files['audio']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400

        if not allowed_file(file.filename):
            return jsonify({'error': 'Unsupported file format'}), 400

        # Secure the filename and save
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        logger.info(f"Audio file saved: {filepath}")

        # Process the audio
        processor = AudioProcessor()
        content_gen = ContentGenerator()
        seo_opt = SEOOptimizer()

        # Step 1: Process audio and get transcription
        transcription_data = processor.process_audio(filepath)
        if not transcription_data.get('transcription'):
            return jsonify({'error': 'Failed to transcribe audio'}), 500

        # Step 2: Generate blog content
        blog_content = content_gen.generate_blog(
            transcription_data['transcription'],
            transcription_data.get('speakers', [])
        )

        # Step 3: Optimize for SEO
        seo_data = seo_opt.optimize_content(blog_content)

        # Combine all data
        result = {
            'transcription': transcription_data['transcription'],
            'blog_content': blog_content,
            'seo_optimization': seo_data,
            'audio_info': {
                'filename': filename,
                'duration': transcription_data.get('duration', 0),
                'speakers': len(transcription_data.get('speakers', []))
            }
        }

        return jsonify(result)

    except Exception as e:
        logger.error(f"Error processing upload: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/download/<format_type>')
def download_blog(format_type):
    """Download the blog in specified format"""
    # This would generate and return the blog file
    # For now, return a placeholder
    return jsonify({'message': f'Download {format_type} not yet implemented'})

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
