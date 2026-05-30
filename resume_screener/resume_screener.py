"""
AI Resume Screener with NLP
A comprehensive resume screening system using Natural Language Processing
"""

import re
import os
from collections import Counter
from typing import List, Dict, Tuple
import json

class ResumeScreener:
    def __init__(self):
        # Common technical skills database
        self.skills_database = {
            'programming': ['python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 
                          'swift', 'kotlin', 'golang', 'rust', 'scala', 'r', 'typescript'],
            'web': ['react', 'angular', 'vue', 'nodejs', 'express', 'django', 'flask',
                   'html', 'css', 'sass', 'webpack', 'nextjs', 'nuxt', 'svelte'],
            'database': ['sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'cassandra',
                        'oracle', 'sqlite', 'dynamodb', 'firebase'],
            'cloud': ['aws', 'azure', 'gcp', 'docker', 'kubernetes', 'terraform',
                     'jenkins', 'circleci', 'ansible', 'helm'],
            'data_science': ['machine learning', 'deep learning', 'tensorflow', 'pytorch',
                           'scikit-learn', 'pandas', 'numpy', 'matplotlib', 'nlp',
                           'computer vision', 'data analysis', 'statistics'],
            'tools': ['git', 'jira', 'confluence', 'slack', 'agile', 'scrum',
                     'tableau', 'power bi', 'excel', 'powerpoint']
        }
        
        # Flatten skills for easy searching
        self.all_skills = []
        for category in self.skills_database.values():
            self.all_skills.extend(category)
    
    def extract_text_from_file(self, filepath: str) -> str:
        """Extract text from resume file"""
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        except Exception as e:
            print(f"Error reading {filepath}: {e}")
            return ""
    
    def tokenize(self, text: str) -> List[str]:
        """Tokenize text into words"""
        # Convert to lowercase and remove special characters
        text = text.lower()
        text = re.sub(r'[^\w\s]', ' ', text)
        tokens = text.split()
        return [t for t in tokens if len(t) > 1]
    
    def extract_email(self, text: str) -> str:
        """Extract email address using regex"""
        pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        match = re.search(pattern, text)
        return match.group(0) if match else "Not found"
    
    def extract_phone(self, text: str) -> str:
        """Extract phone number using regex"""
        patterns = [
            r'\+?\d{1,3}[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',
            r'\d{10}',
            r'\(\d{3}\)\s*\d{3}-\d{4}'
        ]
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(0)
        return "Not found"
    
    def extract_name(self, text: str) -> str:
        """Extract candidate name (first few words, heuristic-based)"""
        lines = text.strip().split('\n')
        for line in lines[:5]:  # Check first 5 lines
            line = line.strip()
            if line and len(line.split()) <= 4 and not '@' in line:
                # Simple heuristic: name is usually 2-4 words at the top
                words = line.split()
                if all(w[0].isupper() for w in words if w):
                    return line
        return "Candidate"
    
    def extract_skills(self, text: str) -> List[str]:
        """Extract skills from resume text using NLP techniques"""
        text_lower = text.lower()
        tokens = self.tokenize(text)
        found_skills = set()
        
        # Single word skills
        for skill in self.all_skills:
            if ' ' not in skill:
                if skill in tokens:
                    found_skills.add(skill)
            else:
                # Multi-word skills
                if skill in text_lower:
                    found_skills.add(skill)
        
        return sorted(list(found_skills))
    
    def extract_experience(self, text: str) -> int:
        """Extract years of experience using regex patterns"""
        patterns = [
            r'(\d+)\+?\s*years?\s*(?:of)?\s*experience',
            r'experience[:\s]+(\d+)\+?\s*years?',
            r'(\d+)\+?\s*yrs',
            r'(\d+)\+?\s*year'
        ]
        
        max_experience = 0
        for pattern in patterns:
            matches = re.findall(pattern, text.lower())
            for match in matches:
                years = int(match)
                max_experience = max(max_experience, years)
        
        return max_experience
    
    def extract_education(self, text: str) -> List[str]:
        """Extract education qualifications"""
        degrees = []
        degree_patterns = [
            r'\b(bachelor|b\.?s\.?|b\.?a\.?|b\.?tech|b\.?e\.?)\b',
            r'\b(master|m\.?s\.?|m\.?a\.?|m\.?tech|mba)\b',
            r'\b(phd|ph\.?d\.?|doctorate)\b',
            r'\b(associate|diploma)\b'
        ]
        
        text_lower = text.lower()
        for pattern in degree_patterns:
            if re.search(pattern, text_lower):
                matches = re.findall(pattern, text_lower)
                degrees.extend(matches)
        
        return list(set(degrees))
    
    def calculate_match_score(self, resume_data: Dict, job_requirements: Dict) -> int:
        """Calculate match score based on job requirements"""
        score = 0
        max_score = 100
        
        required_skills = job_requirements.get('skills', [])
        min_experience = job_requirements.get('experience', 0)
        
        # Skills matching (70% weight)
        if required_skills:
            matched_skills = [s for s in resume_data['skills'] 
                            if any(req.lower() in s.lower() or s.lower() in req.lower() 
                                   for req in required_skills)]
            skill_score = (len(matched_skills) / len(required_skills)) * 70
            score += skill_score
            resume_data['matched_skills'] = matched_skills
        else:
            score += 70
            resume_data['matched_skills'] = []
        
        # Experience matching (30% weight)
        if min_experience > 0:
            if resume_data['experience'] >= min_experience:
                score += 30
            else:
                score += (resume_data['experience'] / min_experience) * 30
        else:
            score += 30
        
        return min(int(score), 100)
    
    def get_status(self, score: int) -> str:
        """Determine candidate status based on score"""
        if score >= 70:
            return "Highly Qualified"
        elif score >= 50:
            return "Qualified"
        else:
            return "Not Qualified"
    
    def screen_resume(self, filepath: str, job_requirements: Dict) -> Dict:
        """Screen a single resume"""
        text = self.extract_text_from_file(filepath)
        
        if not text:
            return None
        
        # Extract information using NLP
        resume_data = {
            'filename': os.path.basename(filepath),
            'name': self.extract_name(text),
            'email': self.extract_email(text),
            'phone': self.extract_phone(text),
            'skills': self.extract_skills(text),
            'experience': self.extract_experience(text),
            'education': self.extract_education(text)
        }
        
        # Calculate match score
        resume_data['match_score'] = self.calculate_match_score(resume_data, job_requirements)
        resume_data['status'] = self.get_status(resume_data['match_score'])
        
        return resume_data
    
    def screen_multiple_resumes(self, resume_folder: str, job_requirements: Dict) -> List[Dict]:
        """Screen multiple resumes from a folder"""
        results = []
        
        # Get all text files in the folder
        if not os.path.exists(resume_folder):
            print(f"Error: Folder '{resume_folder}' not found!")
            return results
        
        files = [f for f in os.listdir(resume_folder) if f.endswith('.txt')]
        
        if not files:
            print("No .txt files found in the folder!")
            return results
        
        print(f"\nProcessing {len(files)} resumes...")
        print("-" * 80)
        
        for filename in files:
            filepath = os.path.join(resume_folder, filename)
            result = self.screen_resume(filepath, job_requirements)
            if result:
                results.append(result)
        
        # Sort by match score (descending)
        results.sort(key=lambda x: x['match_score'], reverse=True)
        
        return results
    
    def print_results(self, results: List[Dict]):
        """Print screening results in a formatted way"""
        print("\n" + "=" * 80)
        print(" " * 25 + "RESUME SCREENING RESULTS")
        print("=" * 80 + "\n")
        
        for i, result in enumerate(results, 1):
            print(f"{i}. {result['name']} ({result['filename']})")
            print(f"   Match Score: {result['match_score']}% | Status: {result['status']}")
            print(f"   Email: {result['email']}")
            print(f"   Phone: {result['phone']}")
            print(f"   Experience: {result['experience']} years")
            print(f"   Education: {', '.join(result['education']) if result['education'] else 'Not specified'}")
            print(f"   Skills Found: {len(result['skills'])}")
            print(f"   Matched Skills: {', '.join(result['matched_skills'][:10])}")
            if len(result['matched_skills']) > 10:
                print(f"                   ... and {len(result['matched_skills']) - 10} more")
            print("-" * 80)
        
        # Summary statistics
        print("\nSUMMARY:")
        print(f"Total Resumes Screened: {len(results)}")
        highly_qualified = sum(1 for r in results if r['status'] == 'Highly Qualified')
        qualified = sum(1 for r in results if r['status'] == 'Qualified')
        not_qualified = sum(1 for r in results if r['status'] == 'Not Qualified')
        print(f"Highly Qualified: {highly_qualified}")
        print(f"Qualified: {qualified}")
        print(f"Not Qualified: {not_qualified}")
        print("=" * 80)
    
    def save_results_to_json(self, results: List[Dict], output_file: str = "screening_results.json"):
        """Save results to JSON file"""
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\nResults saved to {output_file}")


def main():
    """Main function to run the resume screener"""
    print("=" * 80)
    print(" " * 25 + "AI RESUME SCREENER")
    print("=" * 80)
    
    # Initialize screener
    screener = ResumeScreener()
    
    # Get job requirements from user
    print("\nEnter Job Requirements:")
    print("-" * 40)
    
    skills_input = input("Required skills (comma-separated): ")
    required_skills = [s.strip() for s in skills_input.split(',') if s.strip()]
    
    experience_input = input("Minimum years of experience (0 if not required): ")
    min_experience = int(experience_input) if experience_input.isdigit() else 0
    
    job_requirements = {
        'skills': required_skills,
        'experience': min_experience
    }
    
    # Get resume folder path
    resume_folder = input("\nEnter folder path containing resumes (.txt files): ")
    
    # Screen resumes
    results = screener.screen_multiple_resumes(resume_folder, job_requirements)
    
    if results:
        # Print results
        screener.print_results(results)
        
        # Ask if user wants to save results
        save_option = input("\nSave results to JSON file? (y/n): ")
        if save_option.lower() == 'y':
            screener.save_results_to_json(results)
    else:
        print("No resumes were processed successfully.")


if __name__ == "__main__":
    main()