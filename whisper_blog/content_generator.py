import re
import logging
from typing import Dict, List, Optional
from textblob import TextBlob
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from collections import Counter

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

logger = logging.getLogger(__name__)

class ContentGenerator:
    """Handles conversion of transcription to formatted blog content"""

    def __init__(self):
        self.stop_words = set(stopwords.words('english'))

    def preprocess_text(self, text: str) -> str:
        """
        Clean and preprocess the transcription text

        Args:
            text: Raw transcription text

        Returns:
            Cleaned text
        """
        # Remove extra whitespace and normalize
        text = re.sub(r'\s+', ' ', text.strip())

        # Fix common transcription artifacts
        text = re.sub(r'\buh+\b', '', text, flags=re.IGNORECASE)  # Remove 'uh' filler words
        text = re.sub(r'\bum+\b', '', text, flags=re.IGNORECASE)  # Remove 'um' filler words
        text = re.sub(r'\blike\b', '', text, flags=re.IGNORECASE)  # Remove unnecessary 'like'

        # Fix spacing after punctuation
        text = re.sub(r'([.!?])([A-Z])', r'\1 \2', text)

        return text.strip()

    def extract_key_phrases(self, text: str, top_n: int = 10) -> List[str]:
        """
        Extract key phrases from text for potential headings

        Args:
            text: Input text
            top_n: Number of top phrases to return

        Returns:
            List of key phrases
        """
        try:
            blob = TextBlob(text.lower())

            # Extract noun phrases
            noun_phrases = blob.noun_phrases

            # Filter and rank phrases
            filtered_phrases = []
            for phrase in noun_phrases:
                words = phrase.split()
                if len(words) >= 2 and not any(word in self.stop_words for word in words):
                    filtered_phrases.append(phrase)

            # Count frequency and sort
            phrase_counts = Counter(filtered_phrases)
            top_phrases = [phrase for phrase, count in phrase_counts.most_common(top_n)]

            return top_phrases

        except Exception as e:
            logger.error(f"Key phrase extraction failed: {e}")
            return []

    def generate_title(self, text: str) -> str:
        """
        Generate a compelling title from the content

        Args:
            text: Input text

        Returns:
            Generated title
        """
        try:
            sentences = sent_tokenize(text)

            # Find the first substantial sentence
            for sentence in sentences[:3]:  # Check first 3 sentences
                if len(sentence.split()) > 8:  # Substantial sentence
                    # Extract key parts for title
                    words = word_tokenize(sentence)
                    # Capitalize important words
                    title_words = []
                    for word in words[:10]:  # Limit title length
                        if word.lower() not in self.stop_words and word.isalpha():
                            title_words.append(word.capitalize())
                        elif word in ['The', 'A', 'An', 'Is', 'Are', 'Was', 'Were']:
                            title_words.append(word)

                    title = ' '.join(title_words)
                    if len(title) > 20:  # Ensure reasonable length
                        return title
                    else:
                        break

            # Fallback: use key phrases
            key_phrases = self.extract_key_phrases(text, 2)
            if key_phrases:
                title = ' '.join(word.capitalize() for word in key_phrases[0].split())
                return f"The Ultimate Guide to {title}"

            # Last resort
            return "Voice-to-Blog Generated Article"

        except Exception as e:
            logger.error(f"Title generation failed: {e}")
            return "Generated Blog Post"

    def create_introduction(self, text: str, title: str) -> str:
        """
        Generate an engaging introduction for the blog post

        Args:
            text: Full text content
            title: Generated title

        Returns:
            Introduction paragraph
        """
        try:
            sentences = sent_tokenize(text)

            # Use first 2-3 sentences as base for introduction
            intro_sentences = sentences[:3]
            intro_text = ' '.join(intro_sentences)

            # If too short, add hook
            if len(word_tokenize(intro_text)) < 20:
                intro_text = f"In today's fast-paced world, knowledge sharing has never been more important. {intro_text}"

            # Add transition
            intro_text += " In this comprehensive guide, we'll dive deep into the key insights and actionable takeaways."

            return intro_text

        except Exception as e:
            logger.error(f"Introduction generation failed: {e}")
            return f"Welcome to this insightful article on {title}. Let's explore the key points together."

    def structure_content(self, text: str) -> Dict[str, str]:
        """
        Break down content into structured sections with headings

        Args:
            text: Full text content

        Returns:
            Dictionary of sections with headings
        """
        try:
            sentences = sent_tokenize(text)
            key_phrases = self.extract_key_phrases(text, 5)

            sections = {}
            current_section = []
            section_count = 0
            sentences_per_section = max(3, len(sentences) // len(key_phrases)) if key_phrases else 5

            for i, sentence in enumerate(sentences):
                current_section.append(sentence)

                # Create section break
                if (i + 1) % sentences_per_section == 0 and section_count < len(key_phrases):
                    section_heading = key_phrases[section_count].title()
                    sections[f"section_{section_count + 1}"] = {
                        'heading': section_heading,
                        'content': ' '.join(current_section)
                    }
                    current_section = []
                    section_count += 1

            # Add remaining content if any
            if current_section:
                if section_count < len(key_phrases):
                    section_heading = key_phrases[section_count].title()
                else:
                    section_heading = "Final Thoughts"

                sections[f"section_{section_count + 1}"] = {
                    'heading': section_heading,
                    'content': ' '.join(current_section)
                }

            return sections

        except Exception as e:
            logger.error(f"Content structuring failed: {e}")
            return {
                'section_1': {
                    'heading': 'Main Content',
                    'content': text
                }
            }

    def create_conclusion(self, text: str) -> str:
        """
        Generate a strong conclusion for the blog post

        Args:
            text: Full text content

        Returns:
            Conclusion paragraph
        """
        try:
            sentences = sent_tokenize(text)

            # Use last few sentences as base
            conclusion_sentences = sentences[-3:] if len(sentences) >= 3 else sentences[-len(sentences):]
            conclusion_text = ' '.join(conclusion_sentences)

            # Add summary elements
            conclusion_text += " Ultimately, understanding these concepts will help you make informed decisions and achieve better results in your endeavors."

            return conclusion_text

        except Exception as e:
            logger.error(f"Conclusion generation failed: {e}")
            return "In conclusion, the insights shared in this article provide valuable guidance for moving forward. Remember to apply these learnings in your own context."

    def format_blog_post(self, sections: Dict, title: str, introduction: str, conclusion: str) -> str:
        """
        Format the blog post in markdown

        Args:
            sections: Content sections with headings
            title: Blog title
            introduction: Introduction paragraph
            conclusion: Conclusion paragraph

        Returns:
            Formatted blog post in markdown
        """
        blog_content = f"# {title}\n\n"
        blog_content += f"{introduction}\n\n"

        for section_key in sorted(sections.keys()):
            section = sections[section_key]
            blog_content += f"## {section['heading']}\n\n"
            blog_content += f"{section['content']}\n\n"

        blog_content += f"## Conclusion\n\n"
        blog_content += f"{conclusion}\n\n"

        return blog_content

    def generate_blog(self, transcription: str, speakers: List[Dict] = None) -> Dict:
        """
        Complete blog generation from transcription

        Args:
            transcription: Raw transcription text
            speakers: Speaker information (optional)

        Returns:
            Dictionary containing blog content and metadata
        """
        try:
            logger.info("Generating blog content...")

            # Preprocess text
            cleaned_text = self.preprocess_text(transcription)

            # Handle multi-speaker content if available
            if speakers:
                cleaned_text = self._handle_multi_speaker_text(cleaned_text, speakers)

            # Generate components
            title = self.generate_title(cleaned_text)
            introduction = self.create_introduction(cleaned_text, title)
            conclusion = self.create_conclusion(cleaned_text)
            sections = self.structure_content(cleaned_text)

            # Format final blog post
            blog_markdown = self.format_blog_post(sections, title, introduction, conclusion)

            result = {
                'title': title,
                'introduction': introduction,
                'sections': sections,
                'conclusion': conclusion,
                'markdown': blog_markdown,
                'word_count': len(word_tokenize(cleaned_text)),
                'section_count': len(sections)
            }

            logger.info(f"Blog generation completed. Sections: {result['section_count']}, Words: {result['word_count']}")
            return result

        except Exception as e:
            logger.error(f"Blog generation failed: {e}")
            raise

    def _handle_multi_speaker_text(self, text: str, speakers: List[Dict]) -> str:
        """
        Handle text with multiple speakers by organizing content

        Args:
            text: Original text
            speakers: Speaker segment information

        Returns:
            Formatted text with speaker attribution
        """
        if not speakers:
            return text

        # For now, just combine the text with minimal speaker handling
        # Advanced implementation would restructure based on speaker changes
        combined_text = text

        logger.info(f"Processed content with {len(set(s['speaker'] for s in speakers))} speakers")
        return combined_text
