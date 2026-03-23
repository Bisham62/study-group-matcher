def compatibility_score(s1, s2):
    score = 0

    if s1.subject == s2.subject:
        score += 5
    if s1.availability == s2.availability:
        score += 3
    if s1.level != s2.level:
        score += 2

    return score


def match_students(students):
    used = set()
    groups = []

    for i in range(len(students)):
        if i in used:
            continue

        best_group = [students[i]]
        used.add(i)

        best_match = None
        best_score = -1

        for j in range(len(students)):
            if j in used:
                continue

            score = compatibility_score(students[i], students[j])

            if score > best_score:
                best_score = score
                best_match = j

        if best_match is not None:
            best_group.append(students[best_match])
            used.add(best_match)

        groups.append(best_group)

    return groups
