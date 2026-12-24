import { courseStatusLabels } from '../data/mockData.js';

export default function CourseCard({ course, onStatusChange, compact = false }) {
  return (
    <article className={`course-card${compact ? ' course-card--compact' : ''}`}>
      <div className="course-card-top">
        <span className="course-provider">{course.provider}</span>
        <span className={`status-pill status-pill--${course.status}`}>{courseStatusLabels[course.status]}</span>
      </div>
      <h3>{course.title}</h3>
      <p className="course-description">{course.description}</p>
      <div className="course-tags"><span className="skill-tag">{course.skill}</span><span>◷ &nbsp;{course.duration}</span></div>
      <div className="course-card-bottom">
        {course.status === 'completed' ? <span className="score-label">Assessment <strong>{course.score}%</strong></span> : (
          <button className="button button--small button--outline" onClick={() => onStatusChange(course.id, course.status === 'in-progress' ? 'completed' : 'in-progress')}>
            {course.status === 'in-progress' ? 'Mark complete' : 'Start learning'} <span aria-hidden="true">↗</span>
          </button>
        )}
        <a className="text-link" href={course.url} target="_blank" rel="noreferrer">Open resource <span aria-hidden="true">↗</span></a>
      </div>
    </article>
  );
}
