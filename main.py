#%%
import random
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

valor_pacote = 7
valor_album = 75
qtde_pacote = 7
qtde_album = 980


print('Valor do Pacote: ', valor_pacote)
print('Valor do Álbum: ', valor_album)
print('Quantidade Pacote: ', qtde_pacote)
print ('Quantidade Álbum: ', qtde_album)


# %%
def completa_album(qtde_album=980, qtde_pacote=7):

    album = set()
    album

    count = 0
    while len(album) < qtde_album:
        pacote = {random.randint(1, qtde_album) for i in range(7)}
        album = album.union(pacote)
        count += 1

    return count


# %%
albuns = {completa_album() for i in range(100)}
albuns


#%%

plt.hist(albuns)
plt.title('Histograma de Álbuns Completos')
plt.xlabel('Quantidade de Pacotes')
plt.ylabel('Quantidade de Álbuns')
plt.grid(True)
plt.show()


# %%
mediana = pd.Series(list(albuns)).median()
valor_total_pacotes = mediana * valor_pacote
valor_total = valor_total_pacotes + valor_album

print(f'Valor estimado de gasto em pacotes de figurinhas: R$ {valor_total_pacotes}')
print(f'Valor total (pacotes + álbum): R$ {valor_total}')


# %%

def completa_albuns(qtde_album=980, qtde_pacote=7, N=2):

    albuns = [set() for i in range(N)]
    count = 0
    while min([len(a) for a in albuns]) < qtde_album:

        pacote = [random.randint(1, qtde_album) for i in range(7)]
        count += 1

        for f in pacote.copy():
            check_f = False
            for album in albuns:

                if f not in album:
                    album.add(f)
                    pacote.remove(f)
                    break

    return count


df = pd.DataFrame()

for j in range(1, 21):
    print(f'Processando Álbum Collab = {j}...')
    df[f'albuns_collab_{j}'] = [completa_albuns(qtde_album=980, qtde_pacote=7, N=j) / j for i in range(1000)]


df
#%%
# df[f'albuns_collab_{79}'] = [completa_album(qtde_album=980, qtde_pacote=7)]

#%%
df_stats = df.median().reset_index().rename(columns={
    'index': 'Collabs',
    0: 'Qtde. Pacotes',
})

df_stats['Valor'] = df_stats['Qtde. Pacotes'] * valor_pacote + valor_album
df_stats['Qtde. Pessoas'] = df_stats['Collabs'].apply(lambda x: int(x.split('_')[-1]))

df_stats


#%%
sns.barplot(df_stats, x='Qtde. Pessoas', y='Valor', palette='rainbow')
plt.grid()
plt.title('Valor para Completar o Álbum da Copa do Mundo')