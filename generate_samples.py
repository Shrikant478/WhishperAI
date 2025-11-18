#!/usr/bin/env python3
"""
Generate sample blog posts and SEO reports for Whisper Blog system
"""

import os
import json
from datetime import datetime
from whisper_blog.audio_processor import AudioProcessor
from whisper_blog.content_generator import ContentGenerator
from whisper_blog.seo_optimizer import SEOOptimizer

def main():
    print("🔥 Whisper Blog - Sample Content Generator")
    print("=" * 50)

    # Create sample_data directory if it doesn't exist
    os.makedirs('sample_data', exist_ok=True)

    # Initialize components
    audio_processor = AudioProcessor(model_size="base")
    content_gen = ContentGenerator()
    seo_opt = SEOOptimizer()

    # Mock audio processing result
    mock_transcription = """
    Welcome everyone to today's discussion on the future of artificial intelligence and its impact on society. As we explore this fascinating topic, we'll dive into how AI is transforming industries, the ethical considerations we need to address, and what the future might hold for human-AI collaboration.

    Artificial intelligence has evolved from a niche technology to a transformative force across all sectors. From healthcare to education, from manufacturing to creative industries, AI systems are demonstrating capabilities that were once considered the realm of science fiction. Machine learning algorithms can now recognize patterns in complex datasets, natural language processing enables more sophisticated human-computer interaction, and computer vision systems can analyze visual information with remarkable accuracy.

    The healthcare industry is particularly benefiting from AI advancements. Diagnostic tools powered by deep learning can identify medical conditions from imaging data with accuracy rivaling experienced radiologists. Predictive analytics help healthcare providers anticipate patient needs and optimize resource allocation. Drug discovery processes are accelerated through AI-driven molecular analysis and simulation.

    However, as we embrace these technological advances, we must also grapple with important ethical considerations. Bias in AI systems, privacy concerns related to data usage, and the potential for job displacement are issues that demand careful attention. Ensuring that AI development serves humanity's best interests requires ongoing dialogue between technologists, policymakers, and the broader society.

    The future of work is also being reshaped by AI integration. While some traditional roles may be automated, new opportunities are emerging in AI ethics, human-AI interaction design, and the development of AI systems that complement human capabilities rather than replace them. Education systems must adapt to prepare the workforce for this AI-augmented landscape.

    Looking forward, the convergence of AI with other emerging technologies like quantum computing, neuroscience-inspired computing, and advanced robotics promises even more significant breakthroughs. The challenge will be to ensure that these developments contribute to human flourishing and address global challenges such as climate change, healthcare access, and sustainable development.

    In conclusion, artificial intelligence represents both tremendous opportunity and significant responsibility for our generation. By approaching AI development thoughtfully and collaboratively, we can harness its potential to create a more prosperous, equitable, and sustainable future for all.
    """

    print("🎵 Processing sample audio...")
    audio_result = {
        'transcription': mock_transcription.strip(),
        'audio_info': {
            'duration': 247.6,
            'sample_rate': 16000,
            'channels': 1,
            'file_size_mb': 2.8,
            'format': 'WAV'
        },
        'speakers': [{'speaker': 'Speaker 1', 'text': mock_transcription.strip(), 'start': 0, 'end': 247.6}],
        'word_count': len(mock_transcription.split()),
        'language': 'en',
        'duration': 247.6
    }

    print(f"📝 Generated transcription: {audio_result['word_count']} words")

    # Generate blog content
    print("\n📄 Generating blog content...")
    blog_content = content_gen.generate_blog(
        audio_result['transcription'],
        audio_result['speakers']
    )

    print(f"✅ Blog generated: '{blog_content['title']}'")
    print(f"📊 Content: {blog_content['section_count']} sections, {blog_content['word_count']} words")

    # Optimize for SEO
    print("\n🔍 Performing SEO optimization...")
    seo_data = seo_opt.optimize_content(blog_content)

    print(f"🎯 SEO Score: {seo_data['seo_score']['total_score']}% ({seo_data['seo_score']['grade']})")
    print(f"📈 Keywords found: {len(seo_data['keywords'])}")

    # Save sample deliverables
    print("\n💾 Saving deliverables...")

    # Sample Blog Post 1
    blog1_content = blog_content['markdown']
    with open('sample_data/sample_blog_post_1.md', 'w', encoding='utf-8') as f:
        f.write(blog1_content)

    # Generate additional sample blog posts with different topics
    sample_topics = [
        {
            'title': 'The Rise of Sustainable Technology',
            'content': '''
            Today we're exploring sustainable technology and how it's changing our approach to environmental challenges. From renewable energy systems to circular economy principles, technology is enabling us to build a more sustainable future.

            Renewable energy technologies have matured significantly, with solar and wind power becoming increasingly cost-competitive with traditional fossil fuel sources. Smart grid technologies enable more efficient energy distribution, while battery storage solutions address intermittency challenges.

            The concept of circular economy is gaining traction, where products are designed for longevity, repairability, and eventual recycling. IoT sensors enable predictive maintenance, reducing waste and extending product lifecycles. 3D printing allows for localized manufacturing, reducing transportation emissions.

            Digital technologies are transforming environmental monitoring and conservation efforts. Satellite imagery, drone surveillance, and AI-powered analysis help track deforestation, wildlife populations, and climate patterns with unprecedented accuracy.

            Looking ahead, breakthrough technologies in carbon capture, green hydrogen production, and bio-based materials offer promising solutions to climate challenges. The key to success lies in coordinated policy frameworks, private sector innovation, and public awareness campaigns.

            Ultimately, sustainable technology represents our best opportunity to balance economic growth with environmental protection, ensuring a prosperous future for generations to come.
            '''
        },
        {
            'title': 'The Future of Remote Work',
            'content': '''
            Remote work has transformed from a temporary necessity to a permanent feature of modern workplaces. We're examining how organizations and individuals are adapting to this new paradigm and what the future holds.

            The COVID-19 pandemic accelerated the adoption of remote work technologies, forcing companies to rapidly implement collaboration tools, video conferencing systems, and cloud infrastructure. What began as emergency measures has evolved into strategic business approaches.

            Communication technologies have become increasingly sophisticated, with tools like Slack, Microsoft Teams, and Zoom enabling real-time collaboration across geographical boundaries. Video conferencing features like screen sharing, virtual backgrounds, and interactive whiteboards create immersive remote meeting experiences.

            However, remote work also presents unique challenges including maintaining company culture, managing distributed teams, and ensuring work-life balance. Organizations are developing new approaches to performance management, employee engagement, and professional development that work in remote environments.

            The hybrid work model is emerging as a popular solution, combining the flexibility of remote work with the benefits of in-person collaboration. Office spaces are being redesigned as collaboration hubs rather than individual workstations.

            As we look to the future, advances in augmented reality and virtual reality may create more immersive remote work experiences. AI assistants could help manage schedules, prioritize tasks, and facilitate communication.

            The success of remote work depends on thoughtful implementation, clear communication, and ongoing adaptation to both technological and human needs.
            '''
        }
    ]

    for i, topic in enumerate(sample_topics, 2):
        print(f"📄 Generating sample blog {i}: {topic['title']}")

        # Generate content for this topic
        topic_blog = content_gen.generate_blog(topic['content'], [])
        topic_seo = seo_opt.optimize_content(topic_blog)

        # Save to file
        with open(f'sample_data/sample_blog_post_{i}.md', 'w', encoding='utf-8') as f:
            f.write(topic_blog['markdown'])

        # Save SEO report
        seo_report = {
            "blog_title": topic_blog['title'],
            "seo_score": topic_seo['seo_score']['total_score'],
            "seo_grade": topic_seo['seo_score']['grade'],
            "readability_score": topic_seo['readability_analysis']['flesch_reading_ease'],
            "top_keywords": [kw['keyword'] for kw in topic_seo['keywords'][:5]],
            "meta_description": topic_seo['meta_description']
        }

        with open(f'sample_data/seo_report_{i}.json', 'w', encoding='utf-8') as f:
            json.dump(seo_report, f, indent=2)

    # Save main SEO report
    detailed_seo_report = {
        "report_generated": datetime.now().isoformat(),
        "blog_overview": {
            "title": blog_content['title'],
            "word_count": blog_content['word_count'],
            "sections": blog_content['section_count']
        },
        "seo_metrics": {
            "overall_score": seo_data['seo_score']['total_score'],
            "grade": seo_data['seo_score']['grade'],
            "title_score": seo_data['seo_score']['title_score'],
            "keyword_score": seo_data['seo_score']['keyword_density_score'],
            "readability_score": seo_data['seo_score']['readability_score'],
            "structure_score": seo_data['seo_score']['structure_score']
        },
        "keywords": {
            "total_extracted": len(seo_data['keywords']),
            "top_10_keywords": [kw['keyword'] for kw in seo_data['keywords'][:10]],
            "keyword_details": [{
                "keyword": kw['keyword'],
                "score": kw['score'],
                "source": kw['source']
            } for kw in seo_data['keywords'][:10]]
        },
        "readability_analysis": {
            "flesch_reading_ease": seo_data['readability_analysis']['flesch_reading_ease'],
            "flesch_kincaid_grade": seo_data['readability_analysis']['flesch_kincaid_grade'],
            "gunning_fog": seo_data['readability_analysis']['gunning_fog'],
            "smog_index": seo_data['readability_analysis']['smog_index'],
            "average_grade_level": seo_data['readability_analysis']['average_grade_level'],
            "readability_level": seo_data['readability_analysis']['readability_level'],
            "difficult_words": seo_data['readability_analysis']['difficult_words'],
            "recommendations": seo_data['readability_analysis']['recommendations']
        },
        "optimization_suggestions": {
            "meta_description": seo_data['meta_description'],
            "title_suggestions": seo_data['title_suggestions'],
            "seo_feedback": seo_data['seo_score']['feedback']
        }
    }

    with open('sample_data/comprehensive_seo_analysis_report.json', 'w', encoding='utf-8') as f:
        json.dump(detailed_seo_report, f, indent=2, ensure_ascii=False)

    # Save transcription
    with open('sample_data/sample_transcription.txt', 'w', encoding='utf-8') as f:
        f.write("SAMPLE AUDIO TRANSCRIPTION\n")
        f.write("=" * 40 + "\n\n")
        f.write(f"Audio Duration: {audio_result['duration']:.1f} seconds\n")
        f.write(f"Word Count: {audio_result['word_count']}\n")
        f.write(f"Language: {audio_result['language']}\n\n")
        f.write("TRANSCRIPTION:\n")
        f.write("-" * 20 + "\n")
        f.write(audio_result['transcription'])

    # Create summary HTML report
    create_html_summary([blog_content], [seo_data])

    print("\n✅ Sample deliverables generated successfully!")
    print("\n📁 Files created in 'sample_data/' directory:")
    print("   • sample_blog_post_1.md - AI & Machine Learning Discussion")
    print("   • sample_blog_post_2.md - Sustainable Technology")
    print("   • sample_blog_post_3.md - Future of Remote Work")
    print("   • sample_transcription.txt - Sample audio transcription")
    print("   • comprehensive_seo_analysis_report.json - Detailed SEO report")
    print("   • seo_report_2.json & seo_report_3.json - Additional SEO reports")
    print("   • seo_analysis_summary.html - HTML summary report")

    print("\n🎯 SEO Highlights:")
    print(f"   • Main SEO Score: {seo_data['seo_score']['total_score']}%")
    print(f"   • Grade: {seo_data['seo_score']['grade']}")
    print(f"   • Keywords Extracted: {len(seo_data['keywords'])}")
    print(".1f")
    print(f"   • Readability Level: {seo_data['readability_analysis']['readability_level']}")

def create_html_summary(blogs, seo_reports):
    """Create an HTML summary report"""

    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Whisper Blog - Sample Content & SEO Reports</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background: #f5f5f5;
        }}
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            border-radius: 10px;
            text-align: center;
            margin-bottom: 30px;
        }}
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        .stat-card {{
            background: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            text-align: center;
        }}
        .stat-value {{
            font-size: 2.5em;
            font-weight: bold;
            color: #667eea;
            margin-bottom: 10px;
        }}
        .stat-label {{
            color: #666;
            font-size: 0.9em;
        }}
        .blog-samples {{
            display: grid;
            gap: 20px;
        }}
        .blog-card {{
            background: white;
            border-radius: 10px;
            padding: 25px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }}
        .blog-title {{
            color: #667eea;
            font-size: 1.5em;
            margin-bottom: 15px;
            border-bottom: 2px solid #667eea;
            padding-bottom: 10px;
        }}
        .seo-score {{
            display: inline-block;
            padding: 8px 16px;
            background: #28a745;
            color: white;
            border-radius: 20px;
            font-weight: bold;
            margin-bottom: 15px;
        }}
        .keywords {{
            background: #f8f9fa;
            padding: 15px;
            border-radius: 8px;
            margin: 15px 0;
        }}
        .keyword-tags {{
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin-top: 10px;
        }}
        .keyword-tag {{
            background: #667eea;
            color: white;
            padding: 4px 12px;
            border-radius: 15px;
            font-size: 0.85em;
        }}
        .btn {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 12px 24px;
            border-radius: 8px;
            text-decoration: none;
            font-weight: bold;
            display: inline-block;
            margin: 10px 5px 10px 0;
            transition: transform 0.2s;
        }}
        .btn:hover {{
            transform: translateY(-2px);
        }}
        .generated-at {{
            color: #666;
            font-size: 0.9em;
            margin-top: -10px;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🎵 Whisper Blog</h1>
        <p>Voice-to-Blog Content Generation System - Sample Reports</p>
        <p class="generated-at">Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</p>
    </div>

    <div class="stats-grid">
        <div class="stat-card">
            <div class="stat-value">{len(blogs)}</div>
            <div class="stat-label">Sample Blog Posts Generated</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{seo_reports[0]['seo_score']['total_score']}%</div>
            <div class="stat-label">Average SEO Score</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{len(seo_reports[0]['keywords'])}</div>
            <div class="stat-label">Keywords Extracted</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{seo_reports[0]['readability_analysis']['flesch_reading_ease']:.0f}</div>
            <div class="stat-label">Readability Score</div>
        </div>
    </div>

    <div class="blog-samples">
"""

    sample_titles = [
        "AI & Machine Learning: Transforming Society",
        "The Rise of Sustainable Technology",
        "The Future of Remote Work"
    ]

    for i in range(min(len(blogs), len(sample_titles))):
        blog = blogs[i] if i < len(blogs) else blogs[0]
        seo = seo_reports[i] if i < len(seo_reports) else seo_reports[0]
        title = sample_titles[i]

        html_content += f"""
        <div class="blog-card">
            <h2 class="blog-title">{title}</h2>
            <div class="seo-score">
                SEO Score: {seo['seo_score']['total_score']}% ({seo['seo_score']['grade']})
            </div>

            <div class="keywords">
                <h3>Top Keywords:</h3>
                <div class="keyword-tags">
        """

        for kw in seo['keywords'][:8]:
            html_content += f'<span class="keyword-tag">{kw["keyword"]}</span>'

        html_content += f"""
                </div>
            </div>

            <h4>Content Metrics:</h4>
            <ul>
                <li><strong>Word Count:</strong> {blog['word_count']}</li>
                <li><strong>Sections:</strong> {blog['section_count']}</li>
                <li><strong>Title:</strong> {blog['title'][:60]}...</li>
            </ul>

            <h4>SEO Recommendations:</h4>
            <ul>
        """

        for rec in seo['readability_analysis']['recommendations'][:2]:
            html_content += f"<li>{rec}</li>"

        html_content += f"""
            </ul>

            <a href="sample_blog_post_{i+1}.md" class="btn">📄 View Blog Post</a>
            <a href="seo_report_{i+1}.json" class="btn">📊 View SEO Details</a>
        </div>
        """

    html_content += """
    </div>

    <div class="blog-card" style="margin-top: 30px;">
        <h2 class="blog-title">System Capabilities</h2>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; margin-top: 20px;">
            <div>
                <h4>✅ Core Features:</h4>
                <ul>
                    <li>Audio transcription with Whisper AI</li>
                    <li>Speaker diarization</li>
                    <li>Noise reduction processing</li>
                    <li>Structured blog generation</li>
                    <li>SEO optimization</li>
                    <li>Readability analysis</li>
                </ul>
            </div>
            <div>
                <h4>✅ Technical Stack:</h4>
                <ul>
                    <li>Python Flask web framework</li>
                    <li>OpenAI Whisper for transcription</li>
                    <li>Natural language processing</li>
                    <li>TF-IDF keyword extraction</li>
                    <li>Text readability scoring</li>
                    <li>Modern web interface</li>
                </ul>
            </div>
        </div>

        <h4 style="margin-top: 20px;">🚀 Usage:</h4>
        <ol>
            <li>Upload audio files (WAV, MP3, M4A, FLAC, OGG up to 100MB)</li>
            <li>AI transcribes and analyzes content</li>
            <li>System generates structured blog post with SEO optimization</li>
            <li>Download results in Markdown, HTML, or JSON format</li>
        </ol>
    </div>
</body>
</html>
"""

    with open('sample_data/seo_analysis_summary.html', 'w', encoding='utf-8') as f:
        f.write(html_content)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"❌ Error generating samples: {e}")
        import traceback
        traceback.print_exc()
