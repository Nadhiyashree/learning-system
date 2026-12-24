import { useState } from 'react';
import CourseCard from '../components/CourseCard.jsx';
import PageHeader from '../components/PageHeader.jsx';
import { useLearning } from '../context/LearningContext.jsx';
import { getRoleCourses, roleSkills } from '../data/mockData.js';

const filters = ['All courses', 'Recommended', 'In progress', 'Completed'];
const statusForFilter = { Recommended: 'recommended', 'In progress': 'in-progress', Completed: 'completed' };

export default function CourseRecommendations() {
  const { learner, courses, updateCourseStatus } = useLearning();
  const [filter, setFilter] = useState('All courses');
  const missing = (roleSkills[learner.targetRole] || []).filter((skill) => !learner.skills.includes(skill));
  const roleCourses = getRoleCourses(courses, learner.targetRole);
  const visibleCourses = filter === 'All courses' ? roleCourses : roleCourses.filter((course) => course.status === statusForFilter[filter]);
  return (
    <>
      <PageHeader eyebrow="LEARNING, PICKED FOR YOU" title="Course recommendations" description="Useful resources to help you build the skills for your next step." action={<span className="role-chip">For {learner.targetRole}</span>} />
      <div className="course-intro"><div className="course-intro-icon">✧</div><div><strong>Made for your learning path</strong><p>{missing.length ? `Courses are mapped to skills you can explore next, including ${missing.slice(0, 3).join(', ')}.` : 'You are building a great foundation — keep exploring resources to deepen your skills.'}</p></div></div>
      <div className="filter-row" role="tablist" aria-label="Filter courses">{filters.map((item) => <button key={item} role="tab" aria-selected={filter === item} className={`filter-tab${filter === item ? ' filter-tab--active' : ''}`} onClick={() => setFilter(item)}>{item}<span>{item === 'All courses' ? roleCourses.length : roleCourses.filter((course) => course.status === statusForFilter[item]).length}</span></button>)}</div>
      <div className="course-grid course-grid--all">{visibleCourses.map((course) => <CourseCard key={course.id} course={course} onStatusChange={updateCourseStatus} />)}</div>
      {!visibleCourses.length && <div className="panel empty-state"><span>✦</span><h2>Nothing here just yet</h2><p>Try a different filter to see more learning resources.</p></div>}
      <p className="external-resources-note">Learning links open trusted external resources in a new tab.</p>
    </>
  );
}
