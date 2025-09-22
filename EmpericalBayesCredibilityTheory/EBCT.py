import numpy as np


class EmpericalBayesCredibilityTheory:
    def __init__(self, N=0, n=0):
        self.N = N
        self.n = n

    def EBCT1(
        self, x_ij=[], risk=0,
    ):
        x_ij = np.array(x_ij)
        means = np.array(x_ij.mean(axis=1))
        overall_mean = np.sum(means) / self.N

        # t = np.array([])
        # for i in range(len(means)):
        #     x = 0
        #     for j in range(len(x_ij[i])):
        #         x += np.sum((x_ij[i][j] - means[i]) ** 2)
        #     t = np.append(t, x)

        # print(t / (self.n - 1))
        def var1(x):
            return np.var(x, ddof=1)

        e_s2_theta = (1 / self.N) * np.sum(np.apply_along_axis(var1, 1, x_ij))

        var_m_theta = ((1 / (self.N - 1)) * np.sum((means - overall_mean) ** 2)) - (
            (1 / self.n) * e_s2_theta
        )

        z = self.n / (self.n + (e_s2_theta / var_m_theta))
        credibility_premium = (z * means[risk]) + ((1 - z) * overall_mean)

        # print("The risk means are", means)
        # print("The overall risk mean is: ", overall_mean)
        # print("E(s^2(theta)) is: " + str(e_s2_theta))
        # print("Var(m(Theta)) is: " + str(var_m_theta))
        # print("Z = ", str(z))
        # print("Credibility Premium is: ", str(credibility_premium))

        final_dict = {
            "risk_means": list(means),
            "overall_mean": overall_mean,
            "e_s2_theta": e_s2_theta,
            "var_m_theta": var_m_theta,
            "Z": z,
            "credibility_premium": credibility_premium,
        }

        return final_dict

    def EBCT2(
        self, y_ij=[], p_ij=[], future_risk_volume=0, year=0, x_given=False,
    ):
        # Calculations involving the risk volumes "P":
        p = np.array([])
        for i in range(len(p_ij)):
            p = np.append(p, np.sum(p_ij[i]))
        p_bar = np.sum(p)

        p_star = (1 / ((self.N * self.n) - 1)) * np.sum(p * (1 - (p / p_bar)))

        # E(s^2(theta)) Calculation
        mean_dict = {}
        t = np.array([])
        if x_given == True:

            overall_mean = sum(sum(y_ij * p_ij)) / sum(sum(p_ij))

            for i in range(len(y_ij)):
                mean_dict[i] = sum(y_ij[i] * p_ij[i]) / sum(p_ij[i])

            for risk, risk_mean in mean_dict.items():

                t = np.append(
                    t, np.array(np.sum(p_ij[risk] * ((y_ij[risk]) - risk_mean) ** 2)),
                )

        else:
            overall_mean = sum(sum(y_ij)) / sum(sum(p_ij))
            for i in range(len(y_ij)):
                mean_dict[i] = sum(y_ij[i]) / sum(p_ij[i])

            for risk, risk_mean in mean_dict.items():
                t = np.append(
                    t,
                    np.array(
                        np.sum(
                            p_ij[risk] * ((y_ij[risk] / p_ij[risk]) - risk_mean) ** 2
                        )
                    ),
                )

        e_s2_theta = (1 / self.N) * (1 / (self.n - 1)) * sum(t)

        # Var(m)
        var_m_theta = (1 / p_star) * (
            (
                (1 / ((self.N * self.n) - 1))
                * np.sum(p_ij * (((y_ij / p_ij) - overall_mean) ** 2))
            )
            - e_s2_theta
        )

        # Credibility Factor and Credibility Premium
        z = sum(p_ij[year]) / (sum(p_ij[year]) + (e_s2_theta / var_m_theta))
        credibility_premium = (z * mean_dict[year]) + ((1 - z) * overall_mean)
        final_premium = future_risk_volume * credibility_premium

        # print("p_i = ", p)
        # print("P_bar = ", p_bar)
        # print("P* = ", p_star)
        # print("The risk means are", mean_dict)
        # print("The overall risk mean is: ", overall_mean)
        # print("E(s^2(theta)) is: " + str(e_s2_theta))
        # print("Var(m(Theta)) is: " + str(var_m_theta))
        # print("Z = ", str(z))
        # print("Credibility Premium per unit risk volume is: ", str(credibility_premium))
        final_dict = {
            "p_i": list(p),
            "p_bar": p_bar,
            "p_star": p_star,
            "risk_means": mean_dict,
            "overall_mean": overall_mean,
            "e_s2_theta": e_s2_theta,
            "var_m_theta": var_m_theta,
            "Z": z,
            "credibility_premium": credibility_premium,
            "final_premium": final_premium,
        }

        return final_dict
