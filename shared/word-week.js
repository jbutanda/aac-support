/* Core Word of the Week schedule. The full page and the Home page card both read this,
   so every classroom and family sees the same word. */
(function(){
/* First Monday of the rotation. Change this to line the weeks up with the RUSD school calendar. */
var START='2026-08-10';
/* [word id, en example, es example, en home, es home, en school, es school] */
var LIST=[
['more','More bubbles?','¿Más burbujas?','Snack: hand out one piece at a time and model MORE.','Merienda: dé un pedazo a la vez y modele MÁS.','Turn-taking games: MORE turns, MORE paint, MORE blocks.','Juegos por turnos: MÁS turnos, MÁS pintura, MÁS bloques.'],
['go','Ready, set, GO!','Uno, dos, tres... ¡a IR!','Car rides and walks: model GO before you start moving.','En el carro o caminando: modele IR antes de arrancar.','Transitions and races: GO to lunch, GO outside.','Transiciones y carreras: IR al almuerzo, IR afuera.'],
['stop','Stop the music!','¡Para la música!','Tickles and chase: stop the moment they say STOP.','Cosquillas y carreras: pare en cuanto diga PARA.','Freeze dance and songs: model STOP when the music ends.','Baile congelado y canciones: modele PARA cuando acaba la música.'],
['help','I need help.','Necesito ayuda.','Jars and jackets: pause before you help and model HELP.','Frascos y chamarras: haga una pausa antes de ayudar y modele AYUDA.','Model HELP when you need help yourself, out loud.','Modele AYUDA cuando usted necesite ayuda, en voz alta.'],
['look','Look, a dog!','¡Mira, un perro!','Walks and windows: point things out with LOOK.','Paseos y ventanas: señale cosas con MIRA.','Books and science: LOOK at the picture, LOOK at the bug.','Libros y ciencias: MIRA el dibujo, MIRA el insecto.'],
['want','I want that one.','Yo quiero ese.','Choices at meals: “I WANT juice.” Model your own wants too.','Opciones en la comida: “Yo QUIERO jugo.” Modele también lo que usted quiere.','Centers and choice time: model WANT before kids choose.','Centros y tiempo libre: modele QUIERO antes de que escojan.'],
['like','I like it!','¡Me gusta!','Taste tests: share what you LIKE and don’t.','Probar comidas: diga lo que le GUSTA y lo que no.','Art and music: “I LIKE your picture.”','Arte y música: “Me GUSTA tu dibujo.”'],
['alldone','All done!','¡Terminé!','End of meals, baths and games: ALL DONE.','Al terminar la comida, el baño o un juego: TERMINÉ.','Clean-up and end of a task: model ALL DONE.','Al recoger y al terminar una tarea: modele TERMINÉ.'],
['turn','My turn, your turn.','Mi turno, tu turno.','Board games and ball play: MY TURN, YOUR TURN.','Juegos de mesa y pelota: MI TURNO, TU TURNO.','Line-ups and partner work: whose TURN is it?','Filas y trabajo en pareja: ¿de quién es el TURNO?'],
['open','Open the door!','¡Abre la puerta!','Snack bags, doors and boxes: model OPEN first.','Bolsas, puertas y cajas: modele ABRIR primero.','Books and backpacks: OPEN your book, OPEN the bag.','Libros y mochilas: ABRIR el libro, ABRIR la mochila.'],
['what','What is that?','¿Qué es eso?','Mystery bag or new toy: wonder WHAT out loud.','Bolsa misteriosa o juguete nuevo: pregunte QUÉ en voz alta.','Read-alouds: “WHAT happens next?”','Lectura en voz alta: “¿QUÉ pasa después?”'],
['in','Put it in!','¡Ponlo dentro!','Clean-up: toys go IN the box.','Al recoger: los juguetes van DENTRO de la caja.','Sorting and recycling: put it IN the bin.','Clasificar y reciclar: ponlo DENTRO del bote.'],
['again','Again! Again!','¡Otra vez! ¡Otra vez!','Songs and tickles: pause, then AGAIN?','Canciones y cosquillas: haga una pausa y luego ¿OTRA VEZ?','Favorite videos or songs: model AGAIN before you replay.','Videos o canciones favoritas: modele OTRA VEZ antes de repetir.'],
['feel','I feel happy.','Me siento feliz.','Bedtime check-in: how do you FEEL today?','Antes de dormir: ¿cómo te SIENTES hoy?','Morning circle: model how YOU feel first.','Círculo de la mañana: modele primero cómo se siente usted.'],
['where','Where is it?','¿Dónde está?','Hide and seek with toys: WHERE is teddy?','Esconder juguetes: ¿DÓNDE está el osito?','Lost items and maps: WHERE did it go?','Cosas perdidas y mapas: ¿DÓNDE quedó?'],
['make','Let’s make it.','Vamos a hacerlo.','Cooking and crafts: MAKE a sandwich, MAKE a card.','Cocinar y manualidades: HACER un sándwich, HACER una tarjeta.','Art and building: what will you MAKE?','Arte y construcción: ¿qué vas a HACER?']];
function week(off){var d=String(START).split('-').map(Number),s=new Date(d[0],d[1]-1,d[2]);var n=Math.max(0,Math.floor(Math.round((Date.now()-s)/864e5)/7))+(off||0);var i=((n%LIST.length)+LIST.length)%LIST.length;var m=new Date(s);m.setDate(m.getDate()+n*7);return {n:n,entry:LIST[i],monday:m}}
window.AAC_WEEK={START:START,LIST:LIST,week:week};
})();
