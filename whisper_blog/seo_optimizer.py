import re
import logging
import math
from typing import Dict, List, Optional, Tuple
import textstat
from textblob import TextBlob
from collections import Counter
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords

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

class SEOOptimizer:
    """Handles SEO optimization of blog content"""

    def __init__(self):
        self.stop_words = set(stopwords.words('english'))

    def extract_keywords(self, text: str, top_n: int = 10) -> List[Dict]:
        """
        Extract keywords and key phrases from text using multiple methods

        Args:
            text: Input text
            top_n: Number of top keywords to return

        Returns:
            List of keyword dictionaries with scores
        """
        keywords = []

        try:
            # Method 1: TF-IDF based extraction
            tfidf_keywords = self._extract_tfidf_keywords(text, top_n)
            for keyword in tfidf_keywords:
                # Check if already exists
                existing = next((k for k in keywords if k['keyword'].lower() == keyword['keyword'].lower()), None)
                if existing:
                    existing['score'] = max(existing['score'], keyword['score'])
                else:
                    keywords.append(keyword)

            # Method 3: Noun phrase extraction with TextBlob
            blob_keywords = self._extract_blob_keywords(text, top_n)
            for keyword in blob_keywords:
                existing = next((k for k in keywords if k['keyword'].lower() == keyword['keyword'].lower()), None)
                if existing:
                    existing['score'] = max(existing['score'], keyword['score'])
                else:
                    keywords.append(keyword)

            # Sort by score and return top keywords
            keywords.sort(key=lambda x: x['score'], reverse=True)
            return keywords[:top_n]

        except Exception as e:
            logger.error(f"Keyword extraction failed: {e}")
            return []

    def _extract_tfidf_keywords(self, text: str, top_n: int) -> List[Dict]:
        """Extract keywords using simple TF-IDF implementation"""
        try:
            sentences = sent_tokenize(text.lower())

            if len(sentences) < 2:
                return []

            # Simple TF-IDF implementation
            # Tokenize all sentences
            sentence_words = []
            for sentence in sentences:
                words = word_tokenize(sentence)
                filtered_words = [word for word in words if word.isalpha() and word not in self.stop_words]
                sentence_words.append(filtered_words)

            # Calculate document frequency (DF)
            df = Counter()
            total_sentences = len(sentences)

            for words in sentence_words:
                unique_words = set(words)
                for word in unique_words:
                    df[word] += 1

            # Calculate TF-IDF scores
            keyword_scores = {}

            for word in df:
                # IDF calculation
                idf = math.log(total_sentences / (1 + df[word]))

                # Find maximum TF for this word across sentences
                max_tf = 0
                for words in sentence_words:
                    tf = words.count(word) / len(words) if words else 0
                    max_tf = max(max_tf, tf)

                # TF-IDF score
                tfidf_score = max_tf * idf
                keyword_scores[word] = tfidf_score

            # Get top keywords
            top_keywords = sorted(keyword_scores.items(), key=lambda x: x[1], reverse=True)[:top_n]

            keywords = []
            for word, score in top_keywords:
                keywords.append({
                    'keyword': word,
                    'score': score,
                    'source': 'tfidf'
                })

            return keywords

        except Exception as e:
            logger.error(f"TF-IDF keyword extraction failed: {e}")
            return []

    def _extract_blob_keywords(self, text: str, top_n: int) -> List[Dict]:
        """Extract keywords using TextBlob noun phrases"""
        try:
            blob = TextBlob(text)

            # Get noun phrases
            noun_phrases = blob.noun_phrases

            # Filter and score phrases
            filtered_phrases = []
            for phrase in noun_phrases:
                words = phrase.split()
                if len(words) >= 2 and not any(word in self.stop_words for word in words):
                    # Score based on length and relevance
                    score = len(words) * 0.1  # Base score from length
                    if any(len(word) > 4 for word in words):  # Longer words might be more specific
                        score += 0.2
                    filtered_phrases.append((phrase, score))

            # Sort and return top phrases
            filtered_phrases.sort(key=lambda x: x[1], reverse=True)
            keywords = []

            for phrase, score in filtered_phrases[:top_n]:
                keywords.append({
                    'keyword': phrase,
                    'score': score,
                    'source': 'textblob'
                })

            return keywords

        except Exception as e:
            logger.error(f"TextBlob keyword extraction failed: {e}")
            return []

    def generate_meta_description(self, text: str, title: str, max_length: int = 160) -> str:
        """
        Generate SEO-optimized meta description

        Args:
            text: Blog content
            title: Blog title
            max_length: Maximum description length

        Returns:
            Meta description string
        """
        try:
            sentences = sent_tokenize(text)

            # Start with first substantial sentence
            for sentence in sentences:
                if len(sentence) > 50 and len(sentence) < 120:
                    description = sentence.strip()
                    break
            else:
                # Fallback to first sentence
                description = sentences[0][:120] if sentences else ""

            # Add call-to-action
            if len(description) < max_length - 30:
                description += " Learn more in this comprehensive guide."

            # Ensure length constraints
            if len(description) > max_length:
                # Find last complete word before max_length
                description = description[:max_length]
                last_space = description.rfind(' ')
                if last_space > max_length * 0.7:  # Only truncate if reasonable
                    description = description[:last_space]

            return description

        except Exception as e:
            logger.error(f"Meta description generation failed: {e}")
            return f"Discover insights in this comprehensive guide to {title.lower()}."

    def suggest_titles(self, text: str, keywords: List[str], num_suggestions: int = 5) -> List[str]:
        """
        Generate SEO-friendly title suggestions

        Args:
            text: Blog content
            keywords: List of keywords
            num_suggestions: Number of title suggestions

        Returns:
            List of suggested titles
        """
        try:
            titles = []

            # Base patterns for SEO titles
            patterns = [
                "{primary_keyword}: {secondary_concept} Guide",
                "How to {action} with {keyword}",
                "{keyword} - Complete {concept} Guide",
                "The Ultimate {keyword} {concept}",
                "{topic} {action} Strategies and Tips"
            ]

            if keywords:
                primary_keyword = keywords[0] if keywords else "Topic"

                # Extract additional concepts from text
                blob = TextBlob(text[:500])  # First 500 chars
                concepts = [phrase for phrase in blob.noun_phrases if len(phrase.split()) >= 2][:3]

                for i in range(min(num_suggestions, len(patterns))):
                    pattern = patterns[i]

                    # Fill in template with available data
                    title = pattern.format(
                        primary_keyword=primary_keyword.title(),
                        keyword=primary_keyword.title(),
                        secondary_concept=concepts[0] if concepts else "Essential Guide",
                        concept=concepts[1] if len(concepts) > 1 else "Guide",
                        action="Master" if "how" in text.lower() else "Understand",
                        topic=primary_keyword.title()
                    )

                    # Ensure title is not too long
                    if len(title) <= 60:
                        titles.append(title)
                    else:
                        # Shorten if necessary
                        words = title.split()
                        title = ' '.join(words[:6])
                        titles.append(title)

            return titles[:num_suggestions]

        except Exception as e:
            logger.error(f"Title suggestions failed: {e}")
            return [f"Complete Guide to {keywords[0] if keywords else 'Topic'}" for _ in range(num_suggestions)]

    def readability_analysis(self, text: str) -> Dict:
        """
        Perform comprehensive readability analysis

        Args:
            text: Blog content

        Returns:
            Dictionary with readability scores and recommendations
        """
        try:
            analysis = {
                'flesch_reading_ease': textstat.flesch_reading_ease(text),
                'flesch_kincaid_grade': textstat.flesch_kincaid_grade(text),
                'gunning_fog': textstat.gunning_fog(text),
                'smog_index': textstat.smog_index(text),
                'automated_readability_index': textstat.automated_readability_index(text),
                'coleman_liau_index': textstat.coleman_liau_index(text),
                'dale_chall_readability_score': textstat.dale_chall_readability_score(text),
                'difficult_words': textstat.difficult_words(text),
                'linsear_write_formula': textstat.linsear_write_formula(text),
                'text_standard': textstat.text_standard(text, float_output=True)
            }

            # Calculate average reading level
            grade_scores = [
                analysis['flesch_kincaid_grade'],
                analysis['gunning_fog'],
                analysis['smog_index'],
                analysis['automated_readability_index'],
                analysis['coleman_liau_index']
            ]

            analysis['average_grade_level'] = sum(grade_scores) / len(grade_scores)
            analysis['readability_level'] = self._interpret_readability_level(analysis['average_grade_level'])

            # Generate recommendations
            analysis['recommendations'] = self._generate_readability_recommendations(analysis)

            return analysis

        except Exception as e:
            logger.error(f"Readability analysis failed: {e}")
            return {
                'error': 'Readability analysis unavailable',
                'average_grade_level': 8.0,
                'readability_level': 'intermediate'
            }

    def _interpret_readability_level(self, grade_level: float) -> str:
        """Interpret grade level into readable categories"""
        if grade_level <= 6:
            return "beginner_friendly"
        elif grade_level <= 9:
            return "intermediate"
        elif grade_level <= 12:
            return "advanced"
        else:
            return "expert"

    def _generate_readability_recommendations(self, analysis: Dict) -> List[str]:
        """Generate recommendations based on readability scores"""
        recommendations = []

        grade_level = analysis.get('average_grade_level', 8)

        if grade_level > 12:
            recommendations.append("Consider simplifying complex terms and breaking down technical concepts")
            recommendations.append("Use shorter sentences to improve readability")

        if grade_level < 6:
            recommendations.append("Content appears very accessible - ensure it provides sufficient depth")

        if analysis.get('difficult_words', 0) > 10:
            recommendations.append(f"Found {analysis['difficult_words']} difficult words - consider explanations for complex terms")

        # Flesch reading ease recommendations
        flesch_score = analysis.get('flesch_reading_ease', 50)
        if flesch_score < 40:
            recommendations.append("Content may be difficult to read - consider simplifying language")
        elif flesch_score > 60:
            recommendations.append("Content is easy to read - good for broad audience appeal")

        return recommendations

    def seo_score(self, content: Dict, keywords: List[str]) -> Dict:
        """
        Calculate overall SEO score for the content

        Args:
            content: Blog content dictionary
            keywords: List of target keywords

        Returns:
            SEO scoring dictionary
        """
        try:
            score = 0
            max_score = 100
            feedback = []

            # Title optimization (25 points)
            title = content.get('title', '')
            title_score = 0

            if 30 <= len(title) <= 60:
                title_score += 15
            else:
                feedback.append("Title should be 30-60 characters for optimal SEO")

            if keywords and any(keyword.lower() in title.lower() for keyword in keywords[:3]):
                title_score += 10
                feedback.append("Title includes primary keywords ✓")
            else:
                feedback.append("Consider including primary keywords in title")

            # Keyword density (20 points)
            text = content.get('markdown', '')
            keyword_density_score = self._check_keyword_density(text, keywords)

            # Readability (20 points)
            readability = content.get('readability_analysis', {})
            readability_score = 0

            if readability.get('flesch_reading_ease', 0) > 40:
                readability_score += 10

            if readability.get('average_grade_level', 12) <= 12:
                readability_score += 10

            # Content length (15 points)
            word_count = content.get('word_count', 0)
            content_score = 0

            if word_count >= 300:
                content_score += 10
                if word_count >= 1000:
                    content_score += 5

            # Structure (20 points)
            structure_score = 0
            sections = content.get('sections', {})

            if len(sections) >= 3:
                structure_score += 10

            if content.get('section_count', 0) >= 5:
                structure_score += 10

            # Calculate total score
            total_score = title_score + keyword_density_score + readability_score + content_score + structure_score

            result = {
                'total_score': min(total_score, max_score),
                'title_score': title_score,
                'keyword_density_score': keyword_density_score,
                'readability_score': readability_score,
                'content_score': content_score,
                'structure_score': structure_score,
                'feedback': feedback,
                'grade': self._score_to_grade(total_score)
            }

            return result

        except Exception as e:
            logger.error(f"SEO scoring failed: {e}")
            return {
                'total_score': 50,
                'grade': 'C',
                'feedback': ['SEO analysis encountered an error']
            }

    def _check_keyword_density(self, text: str, keywords: List[str]) -> int:
        """Check keyword density score (0-20 points)"""
        try:
            if not keywords:
                return 0

            text_lower = text.lower()
            word_count = len(word_tokenize(text))

            if word_count < 100:
                return 5  # Minimum score for short content

            # Check density of top keywords
            density_score = 0
            primary_keyword = keywords[0].lower()

            primary_count = text_lower.count(primary_keyword)
            primary_density = (primary_count * len(primary_keyword.split())) / word_count * 100

            if 0.5 <= primary_density <= 2.5:
                density_score += 10
            elif primary_density > 2.5:
                density_score += 5  # Slight penalty for over-optimization

            # Check secondary keywords
            secondary_found = sum(1 for kw in keywords[1:3] if kw.lower() in text_lower)
            density_score += secondary_found * 2

            return min(density_score, 20)

        except Exception:
            return 5

    def _score_to_grade(self, score: int) -> str:
        """Convert numerical score to letter grade"""
        if score >= 90:
            return 'A+'
        elif score >= 85:
            return 'A'
        elif score >= 80:
            return 'A-'
        elif score >= 75:
            return 'B+'
        elif score >= 70:
            return 'B'
        elif score >= 65:
            return 'B-'
        elif score >= 60:
            return 'C+'
        elif score >= 55:
            return 'C'
        elif score >= 50:
            return 'C-'
        elif score >= 40:
            return 'D'
        else:
            return 'F'

    def optimize_content(self, content: Dict) -> Dict:
        """
        Complete SEO optimization of blog content

        Args:
            content: Blog content dictionary

        Returns:
            SEO optimization results
        """
        try:
            logger.info("Optimizing content for SEO...")

            # Extract keywords
            text = content.get('markdown', content.get('text', ''))
            keywords = self.extract_keywords(text)

            # Extract keyword list for other functions
            keyword_list = [kw['keyword'] for kw in keywords]

            # Generate SEO elements
            meta_description = self.generate_meta_description(
                content.get('introduction', ''),
                content.get('title', '')
            )

            title_suggestions = self.suggest_titles(text, keyword_list)

            # Perform readability analysis
            readability = self.readability_analysis(text)

            # Calculate SEO score
            seo_score_result = self.seo_score(content, keyword_list)

            result = {
                'keywords': keywords,
                'meta_description': meta_description,
                'title_suggestions': title_suggestions,
                'readability_analysis': readability,
                'seo_score': seo_score_result
            }

            logger.info(f"SEO optimization completed. Score: {seo_score_result['total_score']}")
            return result

        except Exception as e:
            logger.error(f"SEO optimization failed: {e}")
            raise
