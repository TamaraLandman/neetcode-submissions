class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        n = len(accounts)
        par = [i for i in range(n)]
        rank = [1] * n

        def find(n1):
            res = n1

            while res != par[res]:
                res = par[par[res]]
                res = par[res]

            return res

        def union(n1, n2):
            p1, p2 = find(n1), find(n2)
            if p1 == p2:
                return 0
            
            if rank[p2] > rank[p1]:
                par[p1] = p2
                rank[p2] += rank[p1]
            else:
                par[p2] = p1
                rank[p1] += rank[p2]
            return 1

        emailToAcc = {}

        # map every email to the index of the acc it belongs to
        for index, acc in enumerate(accounts):
            # go through the emails
            for email in acc[1:]:
                # if the email is already in the hashmap
                if email in emailToAcc:
                    # union the accounts
                    union(index, emailToAcc[email])

                else:
                    # add it to the map
                    emailToAcc[email] = index

        # create the email groups
        # key = index vals = list of emails
        emailGroup = defaultdict(list)
        # identify 1 acc to act as the leader when merged
        for email, i in emailToAcc.items():
            # find the leader - a single account
            leader = find(i)
            emailGroup[leader].append(email)

        res = []
        for i, emails in emailGroup.items():
            # get the name of the account
            name = accounts[i][0]
            res.append([name] + sorted(emailGroup[i]))
        return res

        
    



