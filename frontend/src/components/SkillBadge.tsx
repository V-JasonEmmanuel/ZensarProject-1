type Props = { skill: string };

export function SkillBadge({ skill }: Props) {
  return <span className="rounded-full bg-indigo-100 px-3 py-1 text-xs font-medium text-indigo-700">{skill}</span>;
}

