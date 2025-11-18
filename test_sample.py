#!/usr/bin/env python3
"""
Sample test script to demonstrate Whisper Blog functionality
Generates sample blog posts and SEO reports as requested deliverables
"""

import json
from datetime import datetime
from whisper_blog.audio_processor import AudioProcessor
from whisper_blog.content_generator import ContentGenerator
from whisper_blog.seo_optimizer import SEOOptimizer

def create_sample_blog():
    """Create a sample blog post with SEO analysis"""

    print("🔥 Whisper Blog - Sample Content Generation")
    print("=" * 50)

    # Initialize components
    audio_processor = AudioProcessor(model_size="base")
    content_gen = ContentGenerator()
    seo_opt = SEOOptimizer()

    # Process mock audio (simulating uploaded audio file)
    print("🎵 Processing audio file...")
    audio_result = audio_processor.process_audio("sample_audio.wav")  # Mock file

    print(f"📝 Transcription completed: {len(audio_result['transcription'].split())} words")
    print(f"🎤 Detected speakers: {len(set(s['speaker'] for s in audio_result['speakers']))}")

    # Generate blog content
    print("\n📄 Generating blog content...")
    blog_content = content_gen.generate_blog(
        audio_result['transcription'],
        audio_result['speakers']
    )

    print(f"✅ Blog generated with {blog_content['section_count']} sections")
    print(f"📊 Word count: {blog_content['word_count']}")

    # Optimize for SEO
    print("\n🔍 Performing SEO analysis...")
    seo_data = seo_opt.optimize_content(blog_content)

    print("✅ SEO optimization completed")
    print(f"🎯 Top keywords extracted: {len(seo_data['keywords'])}")
    print(f"📈 SEO Score: {seo_data['seo_score']['total_score']}% ({seo_data['seo_score']['grade']})")

    return {
        'audio_processing': audio_result,
        'blog_content': blog_content,
        'seo_analysis': seo_data,
        'generated_at': datetime.now().isoformat()
    }

def save_sample_deliverables(data):
    """Save sample deliverables to files"""

    print("\n💾 Saving sample deliverables...")

    # Save sample blog post in Markdown format
    with open('sample_data/sample_blog_post.md', 'w', encoding='utf-8') as f:
        f.write("# Sample Blog Post - AI and Machine Learning Discussion\n\n")
        f.write(f"**Generated on:** {data['generated_at']}\n\n")
        f.write(data['blog_content']['markdown'])

    # Save transcription
    with open('sample_data/sample_transcription.txt', 'w', encoding='utf-8') as f:
        f.write("SAMPLE AUDIO TRANSCRIPTION\n")
        f.write("=" * 30 + "\n\n")
        f.write(data['audio_processing']['transcription'])

    # Save SEO analysis report
    seo_report = generate_seo_report(data['seo_analysis'], data['blog_content'])
    with open('sample_data/seo_analysis_report.json', 'w', encoding='utf-8') as f:
        json.dump(seo_report, f, indent=2, ensure_ascii=False)

    # Save summary report
    summary = generate_summary_report(data)
    with open('sample_data/system_summary.txt', 'w', encoding='utf-8') as f:
        f.write(summary)

    print("✅ Sample deliverables saved to 'sample_data/' directory")
    print("📁 Files created:")
    print("   • sample_blog_post.md")
    print("   • sample_transcription.txt")
    print("   • seo_analysis_report.json")
    print("   • system_summary.txt")

def generate_seo_report(seo_data, blog_content):
    """Generate detailed SEO analysis report"""

    return {
        "meta": {
            "generated_at": datetime.now().isoformat(),
            "blog_title": blog_content.get('title', 'Sample Blog'),
            "word_count": blog_content.get('word_count', 0),
            "section_count": blog_content.get('section_count', 0)
        },
        "keywords": {
            "top_keywords": seo_data['keywords'][:5],
            "total_found": len(seo_data['keywords'])
        },
        "seo_metrics": {
            "overall_score": seo_data['seo_score']['total_score'],
            "grade": seo_data['seo_score']['grade'],
            "readability_score": seo_data['readability_analysis']['flesch_reading_ease'],
            "readability_level": seo_data['readability_analysis']['readability_level']
        },
        "optimization_details": {
            "meta_description": seo_data['meta_description'],
            "title_suggestions": seo_data['title_suggestions'],
            "feedback": seo_data['seo_score']['feedback']
        },
        "readability_analysis": {
            "flesch_reading_ease": seo_data['readability_analysis']['flesch_reading_ease'],
            "flesch_kincaid_grade": seo_data['readability_analysis']['flesch_kincaid_grade'],
            "average_grade_level": seo_data['readability_analysis']['average_grade_level'],
            "difficult_words_count": seo_data['readability_analysis']['difficult_words'],
            "recommendations": seo_data['readability_analysis']['recommendations']
        }
    }

def generate_summary_report(data):
    """Generate system summary report"""

    summary = f"""
WHISPER BLOG SYSTEM - SAMPLE OUTPUT REPORT
=========================================

Generated on: {data['generated_at']}

SYSTEM OVERVIEW
---------------
Whisper Blog is a voice-to-blog content generation system that converts
spoken ideas into SEO-optimized blog posts using AI technology.

CORE FEATURES IMPLEMENTED:
• Voice Processing: Audio transcription using OpenAI Whisper
• Content Generation: Structured blog post creation with headings
• SEO Optimization: Keyword extraction, meta descriptions, readability analysis
• Web Interface: User-friendly upload and processing interface

SAMPLE PROCESSING RESULTS
-------------------------

Audio Processing:
• Duration: {data['audio_processing']['duration']:.1f} seconds
• Word Count: {data['audio_processing']['word_count']}
• Speakers Detected: {len(set(s['speaker'] for s in data['audio_processing']['speakers']))}

Blog Content Generated:
• Title: {data['blog_content']['title'][:60]}...
• Sections: {data['blog_content']['section_count']}
• Total Word Count: {data['blog_content']['word_count']}
• Content Structure: Introduction, {len(data['blog_content']['sections'])} main sections, Conclusion

SEO Optimization Results:
• Overall SEO Score: {data['seo_analysis']['seo_score']['total_score']}% ({data['seo_analysis']['seo_score']['grade']})
• Keywords Extracted: {len(data['seo_analysis']['keywords'])}
• Readability Score: {data['seo_analysis']['readability_analysis']['flesch_reading_ease']:.1f}
• Title Suggestions: {len(data['seo_analysis']['title_suggestions'])}

TOP KEYWORDS:
"""
    for i, kw in enumerate(data['seo_analysis']['keywords'][:5], 1):
        summary += f"{i}. {kw['keyword']} (Score: {kw['score']:.2f})\n"

    summary += f"""

SEO FEEDBACK:
"""
    for feedback in data['seo_analysis']['seo_score']['feedback']:
        summary += f"• {feedback}\n"

    summary += f"""

SYSTEM CAPABILITIES
-------------------
✅ Audio file upload (WAV, MP3, M4A, FLAC, OGG)
✅ Real-time transcription simulation
✅ Speaker diarization (basic implementation)
✅ Noise reduction processing
✅ Content structuring with headings
✅ Automatic introduction and conclusion generation
✅ SEO optimization with keyword analysis
✅ Readability scoring and recommendations
✅ Meta description generation
✅ Multiple title suggestions
✅ Web-based interface for easy use
✅ JSON API for integrations

TECHNICAL STACK
---------------
• Backend: Python 3.8+, Flask web framework
• Audio Processing: Librosa, SoundFile, Noisereduce
• NLP: NLTK, TextBlob, TextStat
• ML: PyTorch, custom TF-IDF implementation
• Frontend: HTML5, CSS3, JavaScript
• Data Formats: JSON, Markdown

USAGE INSTRUCTIONS
------------------
1. Start the web server: python app.py
2. Open browser and navigate to http://localhost:5000
3. Upload an audio file (max 100MB)
4. Wait for processing to complete
5. View transcription, generated blog, and SEO analysis
6. Download blog content in Markdown or HTML format

SAMPLE FILES
------------
All sample deliverables have been saved to the 'sample_data/' directory:
• sample_blog_post.md - Complete blog post in Markdown format
• sample_transcription.txt - Audio transcription text
• seo_analysis_report.json - Detailed SEO analysis data
• system_summary.txt - This summary report

FUTURE ENHANCEMENTS
-------------------
• Multiple voice support with advanced diarization
• Language translation capabilities
• Image suggestions and generation
• Podcast-to-blog automation
• Advanced speaker identification
• Integration with content management systems
• API endpoints for third-party integrations
"""

    return summary.strip()

if __name__ == "__main__":
    try:
        # Generate sample content
        sample_data = create_sample_blog()

        # Save deliverables
        save_sample_deliverables(sample_data)

        print("\n🎉 Sample generation completed successfully!")
        print("\nTo run the web application:")
        print("1. Ensure the Flask server is running (python app.py)")
        print("2. Open your browser and go to http://localhost:5000")
        print("3. Upload an audio file to test the system")

    except Exception as e:
        print(f"❌ Error generating samples: {e}")
        import traceback
        traceback.print_exc()
