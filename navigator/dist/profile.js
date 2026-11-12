/* Four-level profile mathematics. Missing and non-relevant choices are excluded. */
window.ReaLiTeaProfile = {
  summarise(items, answers, titles) {
    return titles.map((title, index) => {
      const group = items.filter(item => item.id[0] === String.fromCharCode(65 + index));
      const rated = group.map(item => answers[item.id]?.level).filter(level => Number.isInteger(level) && level >= 0 && level <= 3);
      return { title, letter: String.fromCharCode(65 + index), total: group.length, rated: rated.length,
        mean: rated.length ? rated.reduce((sum, level) => sum + level + 1, 0) / rated.length : null };
    });
  },
  migrateLegacy(old) {
    const migrated = JSON.parse(JSON.stringify(old));
    for (const answer of Object.values(migrated.answers)) {
      if (Number.isInteger(answer.level) && answer.level >= 0 && answer.level <= 2) answer.level += 1;
      else if (answer.level === 3 || answer.level === 4) answer.level = 4;
    }
    migrated.migrated = true;
    return {answers:migrated.answers, context:migrated.context, plans:migrated.plans, migrated:true};
  }
};
